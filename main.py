import os
import sys
import json
import requests

def solve_challenge():
    print("==================================================")
    print("    Bajaj Finserv Health - Qualifier 1 (PYTHON)   ")
    print("==================================================")
    
    # 1. Candidate Details
    candidate_details = {
        "name": "parichit ahirwar",
        "regNo": "0827CS231175",
        "email": "parichitahirwar@gmail.com"
    }
    
    print("\n[1/4] Candidate Information:")
    print(f"  Name:       {candidate_details['name']}")
    print(f"  Reg No:     {candidate_details['regNo']}")
    print(f"  Email:      {candidate_details['email']}")
    
    # 2. Generate Webhook
    gen_url = "https://bfhldevapigw.healthrx.co.in/hiring/generateWebhook/PYTHON"
    print(f"\n[2/4] Sending POST request to generate webhook...")
    print(f"  URL: {gen_url}")
    
    try:
        gen_res = requests.post(gen_url, json=candidate_details, headers={"Content-Type": "application/json"})
        if gen_res.status_code != 200:
            print(f"  ERROR: Webhook generation failed with status {gen_res.status_code}")
            print(f"  Response: {gen_res.text}")
            sys.exit(1)
            
        gen_data = gen_res.json()
        webhook_url = gen_data.get("webhook")
        access_token = gen_data.get("accessToken")
        
        print("  SUCCESS: Received webhook details.")
        print(f"    Webhook URL: {webhook_url}")
        print(f"    Access Token: {access_token[:20]}...{access_token[-20:]}")
        
    except Exception as e:
        print(f"  ERROR: Webhook generation failed due to connection error: {e}")
        sys.exit(1)
        
    # 3. Read the SQL query from query.sql
    query_file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "query.sql")
    print(f"\n[3/4] Reading SQL query from {query_file_path}...")
    
    try:
        with open(query_file_path, "r", encoding="utf-8") as f:
            sql_query = f.read().strip()
        print("  SUCCESS: Read SQL query:")
        print("--------------------------------------------------")
        print(sql_query)
        print("--------------------------------------------------")
    except Exception as e:
        print(f"  ERROR: Could not read SQL query file: {e}")
        sys.exit(1)
        
    # 4. Submit solution
    print(f"\n[4/4] Submitting final SQL query to webhook URL...")
    
    submit_headers = {
        "Authorization": access_token,
        "Content-Type": "application/json"
    }
    submit_payload = {
        "query": sql_query
    }
    
    try:
        submit_res = requests.post(webhook_url, json=submit_payload, headers=submit_headers)
        print(f"  Status Code: {submit_res.status_code}")
        print(f"  Response:    {submit_res.text}")
        
        if submit_res.status_code == 200:
            res_data = submit_res.json()
            if res_data.get("success"):
                print("\n==================================================")
                print("   CHALLENGE SOLVED & SUBMITTED SUCCESSFULLY!     ")
                print("==================================================")
            else:
                print("\n[!] Warning: Submission processed, but response indicates failure.")
        else:
            print("\n[!] Error: Submission HTTP status is not 200.")
            
    except Exception as e:
        print(f"  ERROR: Submission failed due to connection error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    solve_challenge()
