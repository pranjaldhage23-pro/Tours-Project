# Build Vanilla HTML/CSS/JS Travel Website

This plan details the implementation of a modern, responsive travel agency landing page using vanilla HTML, CSS, and JavaScript. The layout will replicate the designs shown in the provided screenshots, incorporating high-quality random images, dynamic sliders, and smooth animations.

## Proposed Changes

### Core Structure and Architecture

The project will consist of three files: `index.html`, `style.css`, and `script.js`. We will not use any external frameworks (like Tailwind or React) per your request. The design will emphasize modern web aesthetics with dynamic interactions, smooth gradients, and a vibrant color palette centered around an engaging "travel orange" accent.

#### [NEW] index.html
- **Header & Navigation**: A fixed top navigation bar with the logo ("TRAVEL"), main navigation links (Home, Book, Packages, Services, Gallery, Review, Contact), and icons (User login trigger, Search). 
- **Hero Section (Home)**: Full-screen background image slider with a central title ("ADVENTURE IS WORTHWHILE"), subtitle, and a "Discover More" CTA button. Includes slider navigation dots at the bottom.
- **Booking Section**: A split-layout section containing a prominent vector illustration and a "Where To", "How Many", "Arrivals", "Leaving" booking form under a styled "B O O K N O W" text span header.
- **Packages Section**: A grid of visually engaging cards displaying locations (e.g., Mumbai, Hawaii, Sydney), images, descriptions, star ratings, prices, and a CTA per package.
- **Services Section**: A modern grid layout with custom vector icons highlighting services (Affordable Hotels, Food And Drinks, Safety Guide, Around The World, Fastest Travel, Adventures).
- **Login Modal**: A hidden overlay modal that opens when the User icon is clicked. Contains inputs for email, password, "Remember Me" checkbox, and links for forgot password/registration. 

#### [NEW] style.css
- Define a modern CSS variable system for colors (dark slate gray header, dark gray text, vibrant orange accents `#ffa500`), spacing, and typography (Google Fonts - e.g., `Nunito` or `Poppins`).
- Add sophisticated micro-animations:
  - Hover states for buttons with subtle shadow lifts and gradient shifts.
  - Scale effects on the package cards when hovered.
  - Smooth transitions for navigation links.
- Create responsive layouts using CSS Flexbox and CSS Grid suitable for mobile, tablet, and desktop devices.
- Style the custom "letter block" style headers seen in the screenshots for section titles.

#### [NEW] script.js
- **Hero Image Slider**: A function to cycle through different unsplash background images automatically every few seconds and manually when clicking the pagination dots.
- **Login Modal Toggle**: Event listeners to open the login modal when the user icon is clicked, and close it when clicking outside or pressing Escape.
- **Sticky Navbar**: Adjust navigation styles on scroll (adding a shadow or changing transparency).
- **Scroll Reveal Animations**: Add basic Intersection Observer logic to fade-in sections (Packages, Services, Booking form) as the user scrolls down.

## Open Questions

> [!IMPORTANT]
> - Are there any specific Unsplash search keywords you prefer for the random images (e.g., 'nature', 'cityscapes', 'beaches')?
> - Would you like the remaining sections in the navigation (Gallery, Review, Contact) to be implemented with placeholder designs, or focus strictly on the provided screenshot sections?

## Verification Plan

### Test Automated Functions
- Ensure the hero slider navigates automatically and loops correctly.
- Ensure the Login modal can open and close.
- Verify smooth smooth scrolling on clicking nav links.

### Manual Verification
- Review visual parity with the provided screenshots (Header, Hero, Book, Packages, Services, Login Modal).
- Test layout responsiveness on various window sizes.
- Verify that icons, images, and fonts load correctly over the network.
