#!/usr/bin/env python3
"""
Font conversion script for Azonix font
Converts .otf to .woff2, .woff, and .ttf formats
"""

import os
import sys
import fontforge

def convert_font(input_file, output_dir):
    """Convert font to web formats"""
    
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found!")
        return False
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    try:
        # Open the font
        print(f"Opening font: {input_file}")
        font = fontforge.open(input_file)
        
        # Get the font name
        font_name = font.fontname
        if not font_name:
            font_name = "Azonix"
        
        print(f"Font name: {font_name}")
        
        # Convert to TTF first (required for other formats)
        ttf_path = os.path.join(output_dir, f"{font_name}.ttf")
        print(f"Converting to TTF: {ttf_path}")
        font.generate(ttf_path)
        
        # Convert to WOFF
        woff_path = os.path.join(output_dir, f"{font_name}.woff")
        print(f"Converting to WOFF: {woff_path}")
        font.generate(woff_path)
        
        # Convert to WOFF2
        woff2_path = os.path.join(output_dir, f"{font_name}.woff2")
        print(f"Converting to WOFF2: {woff2_path}")
        font.generate(woff2_path)
        
        font.close()
        print("✅ Font conversion completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error converting font: {e}")
        return False

def main():
    # Look for .otf files in current directory
    otf_files = [f for f in os.listdir('.') if f.lower().endswith('.otf')]
    
    if not otf_files:
        print("No .otf files found in current directory!")
        print("Please place your Azonix.otf file in this directory and run the script again.")
        return
    
    print(f"Found {len(otf_files)} .otf file(s):")
    for i, file in enumerate(otf_files, 1):
        print(f"  {i}. {file}")
    
    # Convert the first .otf file found
    input_file = otf_files[0]
    output_dir = "fonts"
    
    print(f"\nConverting: {input_file}")
    print(f"Output directory: {output_dir}")
    
    success = convert_font(input_file, output_dir)
    
    if success:
        print("\n🎉 Conversion complete! Your font files are ready in the 'fonts' directory.")
        print("\nNext steps:")
        print("1. Upload all files to your GitHub repository")
        print("2. Use the CSS code in azonix-font.css in your Carrd project")
    else:
        print("\n❌ Conversion failed. Please check the error messages above.")

if __name__ == "__main__":
    main()
