# Azonix Font - GitHub CDN

This repository serves the Azonix font family for use in web projects, including Carrd websites.

## Font Files

The font files are organized in the `fonts/` directory and can be accessed directly via GitHub's raw URLs.

## Usage in Carrd

### 1. Add CSS to your Carrd Custom Code section:

```css
@font-face {
  font-family: 'Azonix';
  src: url('https://raw.githubusercontent.com/YOUR_USERNAME/custom-font/main/fonts/Azonix.woff2') format('woff2'),
       url('https://raw.githubusercontent.com/YOUR_USERNAME/custom-font/main/fonts/Azonix.woff') format('woff'),
       url('https://raw.githubusercontent.com/YOUR_USERNAME/custom-font/main/fonts/Azonix.ttf') format('truetype');
  font-weight: normal;
  font-style: normal;
  font-display: swap;
}

/* Apply the font to your elements */
.your-custom-class {
  font-family: 'Azonix', sans-serif;
}
```

### 2. Alternative: Use jsDelivr CDN (Recommended)

For better performance, you can use jsDelivr which provides a CDN for GitHub repositories:

```css
@font-face {
  font-family: 'Azonix';
  src: url('https://cdn.jsdelivr.net/gh/YOUR_USERNAME/custom-font@main/fonts/Azonix.woff2') format('woff2'),
       url('https://cdn.jsdelivr.net/gh/YOUR_USERNAME/custom-font@main/fonts/Azonix.woff') format('woff'),
       url('https://cdn.jsdelivr.net/gh/YOUR_USERNAME/custom-font@main/fonts/Azonix.ttf') format('truetype');
  font-weight: normal;
  font-style: normal;
  font-display: swap;
}
```

## File Structure

```
fonts/
├── Azonix.woff2    # Web Open Font Format 2.0 (best compression)
├── Azonix.woff     # Web Open Font Format (good browser support)
└── Azonix.ttf      # TrueType Font (fallback)
```

## Browser Support

- **woff2**: Modern browsers (Chrome, Firefox, Safari, Edge)
- **woff**: Older browsers
- **ttf**: Fallback for very old browsers

## Performance Tips

1. Use `font-display: swap` to prevent invisible text during font loading
2. Prefer woff2 format for better compression
3. Consider using jsDelivr CDN for better global performance
4. Test font loading on different devices and connections

## License

Make sure you have the proper license to distribute this font. If you don't own the rights to Azonix, please ensure you have permission to serve it publicly.

