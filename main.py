import time
import ooo_checker
import email_manager
import config
import re

def extract_email_address(from_header):
    """Extracts the email address from a 'From' header."""
    # This is a basic regex, could be improved
    match = re.search(r'<(.+?)>', from_header)
    if match:
        return match.group(1)
    return from_header

def main():
    print("Starting Out of Office Automation...")
    
    # Ensure status file exists
    if not ooo_checker.is_out_of_office():
        print("Initial status is NOT OOO. Run scripts/set_ooo.py to change.")
    
    while True:
        try:
            if ooo_checker.is_out_of_office():
                print("Checking for new emails...")
                new_emails = email_manager.get_unread_emails()
                print(f"DEBUG: Found {len(new_emails)} emails to process.")
                
                for email_data in new_emails:
                    sender = extract_email_address(email_data["from"])
                    print(f"DEBUG: Processing email from '{sender}'")
                    
                    # Avoid replying to self or bots (simple check)
                    if sender == config.EMAIL_ADDRESS or "no-reply" in sender:
                        print(f"Skipping reply to {sender}")
                        continue
                        
                    print(f"Sending OOO reply to {sender}")
                    result = email_manager.send_ooo_reply(sender)
                    print(f"DEBUG: Send result: {result}")
            else:
                print("User is currently IN office. Monitoring paused.")
            
            # Sleep for a minute before next check
            time.sleep(60)
            
        except KeyboardInterrupt:
            print("Stopping...")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")
            time.sleep(60)

if __name__ == "__main__":
    main()
