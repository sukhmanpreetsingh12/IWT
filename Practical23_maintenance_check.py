import os, re

def check_html_links(directory):
    pattern = re.compile(r'(?:href|src)="([^"#:]+)"')
    broken_count = 0
    print(f"Scanning directory: {directory} for broken local links...")
    
    for filename in os.listdir(directory):
        if filename.endswith(".html"):
            file_path = os.path.join(directory, filename)
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            for link in pattern.findall(content):
                if not os.path.exists(os.path.join(directory, link)):
                    print(f"❌ BROKEN LINK FOUND in {filename}: {link}")
                    broken_count += 1
                    
    if broken_count == 0:
        print("✅ Maintenance complete: All local links are valid.")
    else:
        print(f"⚠️ Action Required: {broken_count} broken links detected.")

# check_html_links('./portfolio_dir')
