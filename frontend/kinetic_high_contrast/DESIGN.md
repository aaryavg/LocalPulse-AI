---
name: Kinetic High-Contrast
colors:
  surface: '#131313'
  surface-dim: '#131313'
  surface-bright: '#393939'
  surface-container-lowest: '#0e0e0e'
  surface-container-low: '#1b1b1c'
  surface-container: '#202020'
  surface-container-high: '#2a2a2a'
  surface-container-highest: '#353535'
  on-surface: '#e5e2e1'
  on-surface-variant: '#e3bfb3'
  inverse-surface: '#e5e2e1'
  inverse-on-surface: '#303030'
  outline: '#aa897f'
  outline-variant: '#5b4138'
  surface-tint: '#ffb59c'
  primary: '#ffb59c'
  on-primary: '#5c1900'
  primary-container: '#ff5f1f'
  on-primary-container: '#561700'
  inverse-primary: '#ab3600'
  secondary: '#a5e7ff'
  on-secondary: '#003543'
  secondary-container: '#00d2ff'
  on-secondary-container: '#00566a'
  tertiary: '#2ae500'
  on-tertiary: '#053900'
  tertiary-container: '#1dab00'
  on-tertiary-container: '#043500'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#ffdbcf'
  primary-fixed-dim: '#ffb59c'
  on-primary-fixed: '#390c00'
  on-primary-fixed-variant: '#832700'
  secondary-fixed: '#b6ebff'
  secondary-fixed-dim: '#47d6ff'
  on-secondary-fixed: '#001f28'
  on-secondary-fixed-variant: '#004e60'
  tertiary-fixed: '#79ff5b'
  tertiary-fixed-dim: '#2ae500'
  on-tertiary-fixed: '#022100'
  on-tertiary-fixed-variant: '#095300'
  background: '#131313'
  on-background: '#e5e2e1'
  surface-variant: '#353535'
typography:
  h1:
    fontFamily: Montserrat
    fontSize: 48px
    fontWeight: '800'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  h2:
    fontFamily: Montserrat
    fontSize: 32px
    fontWeight: '700'
    lineHeight: '1.2'
    letterSpacing: 0.01em
  h3:
    fontFamily: Montserrat
    fontSize: 24px
    fontWeight: '700'
    lineHeight: '1.2'
  h1-mobile:
    fontFamily: Montserrat
    fontSize: 32px
    fontWeight: '800'
    lineHeight: '1.1'
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.5'
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1'
    letterSpacing: 0.05em
  data-display:
    fontFamily: Montserrat
    fontSize: 28px
    fontWeight: '700'
    lineHeight: '1'
    letterSpacing: -0.04em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  xs: 8px
  sm: 16px
  md: 24px
  lg: 40px
  xl: 64px
  container-max: 1440px
  gutter: 24px
---

## Brand & Style
The design system is engineered for "LocalPulse AI," a platform that demands high energy, speed, and athletic precision. The brand personality is aggressive, motivating, and tech-forward, catering to fitness studio owners who value efficiency and performance.

The aesthetic follows a **High-Contrast / Dark Mode** direction with elements of **Cyber-Athleticism**. It utilizes deep blacks to create infinite depth, allowing the "Electric Orange" primary color to vibrate against the background. Visual motifs include subtle neon glows, sharp linear accents, and a "performance-dashboard" feel that suggests real-time automation and movement.

## Colors
The palette is rooted in a "Pitch Black" foundation to maximize OLED efficiency and visual impact. 

- **Primary (Electric Orange):** Reserved for the most critical calls to action (CTA), active states, and brand-defining moments. Use with a subtle outer glow (0 0 12px rgba(255, 95, 31, 0.4)) to simulate illumination.
- **Secondary (Cyber Blue):** Used for data visualization, secondary metrics, and informational icons. It provides a cool "tech" counterpoint to the heat of the orange.
- **Success (Neon Green):** Specifically for revenue growth, completed bookings, and positive health metrics.
- **Neutrals:** A tiered system of grays (Rich Black to Dark Gray) defines hierarchy without relying on borders.

## Typography
The typography system creates a sharp contrast between "Instructional" (Body) and "Motivational" (Headings) text. 

**Headlines** must always be uppercase Montserrat with tight tracking to evoke the feel of sportswear branding and high-performance editorial design. **Body text** utilizes Inter for its exceptional legibility on dark backgrounds, ensuring that complex management data remains readable. Use the **Data Display** style for large numbers like member counts or revenue figures to emphasize the "AI-driven" results.

## Layout & Spacing
The layout uses a **Fluid 12-Column Grid** for desktop and a **Single Column** for mobile. 

Spacing is intentionally generous to prevent the dark UI from feeling cramped. Use "md" (24px) as the standard padding for containers and "lg" (40px) for section vertical spacing. Elements should feel "fast" through the use of horizontal alignment and clear, rigid groupings.

## Elevation & Depth
Depth is achieved through **Tonal Layering** rather than traditional drop shadows. 

1. **Level 0 (Background):** #080808 — The canvas.
2. **Level 1 (Cards/Containers):** #121212 — Subtle separation from the background.
3. **Level 2 (Modals/Popovers):** #1E1E1E — Uses a thin 1px border of #2A2A2A to define edges.

**Glow Effects:** Only Primary Action buttons and Active Status indicators should use an outer glow. This "Cyber-Glow" creates a sense of light-emission in a dark environment.

## Shapes
The design uses a **Rounded** (12px) language. This radius is sharp enough to feel professional and technical, but rounded enough to feel modern and accessible. 

- **Standard Elements:** 12px (0.75rem) for cards and main buttons.
- **Small Elements:** 4px for checkboxes and tags.
- **System Icons:** Should follow a "Bold/Solid" weight with a matching 2px corner radius to harmonize with the UI components.

## Components
- **Buttons:** Primary buttons use #FF5F1F with white uppercase text. Secondary buttons use a ghost style (transparent background, orange border). Both feature a 200ms transition on hover with a slight scale-up (1.02x).
- **Cards:** Surface color #121212 with no border. On hover, apply a 1px border of Cyber Blue to indicate interactivity.
- **Input Fields:** Darker than the surface (#080808) with a 1px border of #2A2A2A. On focus, the border transitions to Electric Orange with a 2px glow.
- **Data Chips:** Small, condensed capsules using #1E1E1E background. If the chip represents a status (e.g., "Active"), use a small leading dot in Neon Green or Cyber Blue.
- **Progress Bars:** Thin, high-contrast tracks. Use the Cyber Blue for general progress and Electric Orange for "Heat Maps" or "Peak Capacity."
- **Lists:** Use #121212 rows with a 1px bottom divider of #1E1E1E. Interactive rows should have a subtle background shift to #1E1E1E on hover.