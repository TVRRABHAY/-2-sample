import os
import glob

os.makedirs('assets/images', exist_ok=True)

html_files = glob.glob('*.html')

old_logo_1 = '''<a href="index.html" class="logo">
                <i class="fa-solid fa-eye" style="color: #60a5fa;"></i> Eye 2 I
            </a>'''
            
old_logo_2 = '''<a href="index.html" class="logo"><i class="fa-solid fa-eye" style="color: #60a5fa;"></i> Eye 2 I</a>'''

new_logo = '''<a href="index.html" class="logo">
                <img src="assets/images/logo.png" alt="Eye 2 I Logo" style="height: 50px;">
            </a>'''

old_footer_logo = '''<a href="index.html" class="logo" style="margin-bottom: 1rem; display: inline-block;">
                        <i class="fa-solid fa-eye" style="color: #60a5fa;"></i> Eye 2 I
                    </a>'''
                    
new_footer_logo = '''<a href="index.html" class="logo" style="margin-bottom: 1rem; display: inline-block;">
                        <img src="assets/images/logo.png" alt="Eye 2 I Logo" style="height: 60px;">
                    </a>'''

updated_count = 0
for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    original = content
        
    content = content.replace(old_logo_1, new_logo)
    content = content.replace(old_logo_2, new_logo)
    content = content.replace(old_footer_logo, new_footer_logo)
    
    if content != original:
        updated_count += 1
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
            
print(f'Updated logos in {updated_count} files.')
