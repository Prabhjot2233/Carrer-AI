# 🎨 CareerMatch AI - Color Scheme & Branding Guide

## Brand Identity

**Name:** CareerMatch AI  
**Tagline:** AI-Powered Career Matching  
**Style:** Professional, Modern, Tech-Forward

---

## 🎨 Primary Color Palette

### Main Colors

```css
/* Dark Navy - Professional & Trustworthy */
--navy-darkest:  #0f2027
--navy-dark:     #203a43
--navy-medium:   #2c5364
--navy-base:     #1a1a2e

/* Cyan Blue - Technology & Innovation */
--cyan-bright:   #00d4ff
--cyan-medium:   #0099ff

/* Mint Green - Success & Growth */
--mint-bright:   #00ffaa
--mint-medium:   #00c9a7
--mint-dark:     #00b894
```

### Accent Colors

```css
/* Red - Alerts & Missing Items */
--red-bright:    #ff6b6b
--red-medium:    #ee5a6f

/* Yellow - Recommendations */
--yellow:        #ffd60a

/* Neutral */
--white:         #ffffff
--gray-light:    #f8f9fa
--text-dark:     #1a1a2e
```

---

## 🎯 Color Usage Guide

### Backgrounds
- **Page Background:** Navy gradient (animated)
- **Cards:** White with dark navy header
- **Match Details:** Dark navy (#16213e)
- **Statistics:** Dark gradient with cyan border

### Buttons
- **Primary CTA:** Cyan gradient (#00d4ff → #0099ff)
- **Secondary:** Mint gradient (#00c9a7 → #00b894)
- **Hover:** Brighter versions + glow effect

### Badges
- **Success/Matching:** Mint green gradient
- **Error/Missing:** Red gradient
- **Info:** Cyan gradient

### Text
- **Headings:** Dark navy or white (on dark bg)
- **Body:** Dark navy
- **Links:** Cyan
- **Brand Name:** Gradient (cyan → mint)

---

## 🔤 Typography

```css
/* Primary Font */
font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto

/* Font Weights */
Regular: 400
Medium:  500
Semibold: 600
Bold:    700

/* Font Sizes */
Brand Name:  1.5rem
Headings:    1.25-2rem
Body:        1rem
Small:       0.85rem
```

---

## ✨ Effects & Shadows

### Glow Effects
```css
/* Cyan Glow */
box-shadow: 0 4px 15px rgba(0, 153, 255, 0.3);
box-shadow: 0 0 20px rgba(0, 212, 255, 0.5); /* Stronger */

/* Mint Glow */
box-shadow: 0 4px 15px rgba(0, 201, 167, 0.3);

/* Text Glow */
text-shadow: 0 0 20px rgba(0, 212, 255, 0.5);
```

### Card Shadows
```css
/* Default */
box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.2);

/* Hover */
box-shadow: 0 15px 35px rgba(0, 212, 255, 0.3);
```

---

## 🎨 Gradients

### Background Gradient
```css
background: linear-gradient(-45deg, #0f2027, #203a43, #2c5364, #1a1a2e);
background-size: 400% 400%;
animation: gradientShift 20s ease infinite;
```

### Button Gradients
```css
/* Primary */
background: linear-gradient(135deg, #00d4ff 0%, #0099ff 100%);

/* Success */
background: linear-gradient(135deg, #00c9a7 0%, #00b894 100%);
```

### Text Gradient (Brand)
```css
background: linear-gradient(135deg, #00d4ff 0%, #00ffaa 100%);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
```

### Card Header
```css
background: linear-gradient(135deg, #0f2027 0%, #2c5364 100%);
border-bottom: 3px solid #00d4ff;
```

---

## 🎯 Icon Colors

Using Font Awesome icons:

```css
/* Primary/Tech Icons */
color: #00d4ff;  /* Cyan */

/* Success/Career Icons */
color: #00ffaa;  /* Mint */

/* Warning/Alert Icons */
color: #ffd60a;  /* Yellow */

/* Error Icons */
color: #ff6b6b;  /* Red */
```

---

## 📱 Responsive Breakpoints

```css
/* Mobile */
@media (max-width: 768px)

/* Tablet */
@media (min-width: 769px) and (max-width: 1024px)

/* Desktop */
@media (min-width: 1025px)
```

---

## 🎨 UI Components

### Navbar
- Background: Dark transparent with blur
- Text: White
- Brand: Gradient text (cyan→mint)
- Border: Subtle white rgba

### Cards
- Background: White/Light gray
- Header: Dark navy gradient
- Border: Cyan accent (3px on bottom)
- Radius: 20px

### Buttons
- Height: 45-50px
- Padding: 14px 35px
- Radius: 8px
- Font Weight: 600
- Letter Spacing: 0.5px

### Badges
- Padding: 0.6em 1em
- Radius: 20px (pill shape)
- Font Weight: 600
- Letter Spacing: 0.3px

### Forms
- Border: 2px solid cyan rgba
- Focus: Cyan glow
- Radius: 8px
- Padding: 12px

---

## ✨ Animation Timing

```css
/* Quick Interactions */
transition: 0.2s ease;

/* Standard */
transition: 0.3s ease;

/* Slow/Dramatic */
transition: 0.5s ease;

/* Background Animation */
animation: 20s ease infinite;

/* Pulse Effect */
animation: 2s infinite;
```

---

## 🎯 Match Score Colors

```css
/* Excellent (80-100%) */
color: #00ffaa;  /* Mint green */

/* Great (65-79%) */
color: #00d4ff;  /* Cyan */

/* Good (50-64%) */
color: #ffd60a;  /* Yellow */

/* Fair (35-49%) */
color: #ff9f40;  /* Orange */

/* Low (0-34%) */
color: #ff6b6b;  /* Red */
```

---

## 🎨 Live Indicator

```css
.pulse-dot {
    background: #00ffaa;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    box-shadow: 0 0 10px #00ffaa;
    animation: pulse-ring 1.5s infinite;
}
```

---

## 📊 Chart/Progress Colors

```css
/* Progress Bar Background */
background: rgba(255, 255, 255, 0.1);

/* Progress Bar Fill */
background: linear-gradient(90deg, #00d4ff, #0099ff);
box-shadow: 0 0 10px rgba(0, 212, 255, 0.5);
```

---

## 🎯 Best Practices

### Do's ✅
- Use cyan for primary actions
- Use mint for success states
- Keep backgrounds dark
- Use gradients for emphasis
- Add glow effects to important elements
- Maintain consistent border radius (8-20px)
- Use Inter font family

### Don'ts ❌
- Don't use bright backgrounds
- Don't mix too many colors
- Don't use pure black
- Don't use emojis as icons
- Don't use default system fonts
- Don't overuse animations

---

## 🚀 Brand Consistency

**Logo/Brand:**
- Always use gradient effect on "CareerMatch"
- Include "AI" suffix in smaller text
- Use chart-line icon (fa-chart-line)
- Color: Cyan to Mint gradient

**Tone:**
- Professional
- Modern
- Tech-forward
- Trustworthy
- Innovative

**Visual Style:**
- Clean and minimal
- Dark with bright accents
- Smooth animations
- Professional icons
- Corporate feel

---

## 📝 Quick Reference

```css
/* Copy-Paste Starter */
:root {
    --navy: #0f2027;
    --cyan: #00d4ff;
    --mint: #00ffaa;
    --white: #ffffff;
    
    --primary-gradient: linear-gradient(135deg, #00d4ff 0%, #0099ff 100%);
    --success-gradient: linear-gradient(135deg, #00c9a7 0%, #00b894 100%);
    --background-gradient: linear-gradient(-45deg, #0f2027, #203a43, #2c5364, #1a1a2e);
    
    --cyan-glow: 0 4px 15px rgba(0, 153, 255, 0.3);
    --mint-glow: 0 4px 15px rgba(0, 201, 167, 0.3);
}
```

---

**This color scheme creates a professional, modern, trustworthy appearance perfect for a career-focused AI tool!** 🎨✨
