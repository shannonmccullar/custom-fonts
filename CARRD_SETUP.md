# Setting Up Azonix Font in Carrd

## Step-by-Step Instructions

### 1. Prepare Your Font Files
- Place your Azonix font files in the `fonts/` directory
- Ensure you have the following formats:
  - `Azonix.woff2` (recommended - best compression)
  - `Azonix.woff` (good browser support)
  - `Azonix.ttf` (fallback)

### 2. Upload to GitHub
1. Create a new GitHub repository named `custom-font`
2. Upload all files from this directory
3. Note your GitHub username for the next step

### 3. Configure Carrd
1. Open your Carrd project
2. Go to **Settings** → **Custom Code**
3. In the **CSS** section, paste the following code:

```css
@font-face {
  font-family: 'Azonix';
  src: url('https://cdn.jsdelivr.net/gh/shannonmccullar/custom-fonts@main/fonts/AzonixRegular.woff2') format('woff2'),
       url('https://cdn.jsdelivr.net/gh/shannonmccullar/custom-fonts@main/fonts/AzonixRegular.woff') format('woff'),
       url('https://cdn.jsdelivr.net/gh/shannonmccullar/custom-fonts@main/fonts/AzonixRegular.ttf') format('truetype');
  font-weight: normal;
  font-style: normal;
  font-display: swap;
}
```

**Replace `YOUR_USERNAME` with your actual GitHub username.**

### 4. Apply the Font
You have several options to apply the font:

#### Option A: Apply to Specific Elements
Add this CSS to target specific elements:
```css
.your-custom-class {
  font-family: 'Azonix', sans-serif;
}
```

#### Option B: Apply to All Text
Add this CSS to apply to all text:
```css
body {
  font-family: 'Azonix', sans-serif;
}
```

#### Option C: Apply to Headings Only
Add this CSS to apply only to headings:
```css
h1, h2, h3, h4, h5, h6 {
  font-family: 'Azonix', sans-serif;
}
```

### 5. Test Your Setup
1. Save your Carrd project
2. Preview your site
3. Check that the font loads correctly
4. Test on different devices and browsers

## Troubleshooting

### Font Not Loading?
1. Check that your GitHub repository is public
2. Verify the file paths are correct
3. Ensure the font files are actually uploaded
4. Check browser console for errors

### Font Loading Slowly?
1. Consider using only woff2 format for modern browsers
2. Use `font-display: swap` (already included in the code)
3. Test with jsDelivr CDN (already configured)

### Font Not Applying?
1. Make sure your CSS selectors are correct
2. Check that the font-family name matches exactly
3. Try using `!important` if needed (though not recommended)

## Performance Optimization

- The `font-display: swap` property ensures text remains visible during font loading
- woff2 format provides the best compression
- jsDelivr CDN offers global distribution for faster loading
- Consider preloading the font for critical text

## Legal Considerations

- Ensure you have the right to distribute the Azonix font
- Check the font's license terms
- Consider adding a license file to your repository if required

