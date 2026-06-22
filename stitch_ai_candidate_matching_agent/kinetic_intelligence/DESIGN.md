---
name: Kinetic Intelligence
colors:
  surface: '#0b1326'
  surface-dim: '#0b1326'
  surface-bright: '#31394d'
  surface-container-lowest: '#060e20'
  surface-container-low: '#131b2e'
  surface-container: '#171f33'
  surface-container-high: '#222a3d'
  surface-container-highest: '#2d3449'
  on-surface: '#dae2fd'
  on-surface-variant: '#c7c4d7'
  inverse-surface: '#dae2fd'
  inverse-on-surface: '#283044'
  outline: '#908fa0'
  outline-variant: '#464554'
  surface-tint: '#c0c1ff'
  primary: '#c0c1ff'
  on-primary: '#1000a9'
  primary-container: '#8083ff'
  on-primary-container: '#0d0096'
  inverse-primary: '#494bd6'
  secondary: '#ddb7ff'
  on-secondary: '#490080'
  secondary-container: '#6f00be'
  on-secondary-container: '#d6a9ff'
  tertiary: '#4cd7f6'
  on-tertiary: '#003640'
  tertiary-container: '#009eb9'
  on-tertiary-container: '#002f38'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#e1e0ff'
  primary-fixed-dim: '#c0c1ff'
  on-primary-fixed: '#07006c'
  on-primary-fixed-variant: '#2f2ebe'
  secondary-fixed: '#f0dbff'
  secondary-fixed-dim: '#ddb7ff'
  on-secondary-fixed: '#2c0051'
  on-secondary-fixed-variant: '#6900b3'
  tertiary-fixed: '#acedff'
  tertiary-fixed-dim: '#4cd7f6'
  on-tertiary-fixed: '#001f26'
  on-tertiary-fixed-variant: '#004e5c'
  background: '#0b1326'
  on-background: '#dae2fd'
  surface-variant: '#2d3449'
typography:
  display-lg:
    fontFamily: Outfit
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  display-lg-mobile:
    fontFamily: Outfit
    fontSize: 36px
    fontWeight: '700'
    lineHeight: 44px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Outfit
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Outfit
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 4px
  gutter: 24px
  margin-desktop: 40px
  margin-mobile: 16px
  container-max-width: 1440px
---

## Brand & Style

This design system is engineered for the next generation of enterprise HR, blending the precision of data-driven AI with a sophisticated, human-centric interface. The personality is authoritative yet visionary—evoking the feeling of a command center for human capital.

The aesthetic direction is **Elite Modernism with Glassmorphism**. It utilizes deep slate surfaces, precision-milled borders, and translucent glass layers to create a sense of multi-dimensional depth. Motion is a core tenet; transitions should feel fluid and weightless, reflecting the dynamic nature of real-time workforce intelligence. The target audience is C-suite executives and HR leaders who require a tool that feels as powerful and polished as a high-end financial terminal, but with the approachability of modern consumer software.

## Colors

The palette is anchored in a **Dark-First** philosophy. The foundation uses Zinc-950 for the deepest backgrounds and Slate-900 for primary containers, providing a grounded, professional atmosphere.

- **Primary & Secondary:** A vibrant pairing of Indigo (#6366f1) and Violet (#a855f7) is used for active states, primary actions, and AI-driven insights. 
- **Gradients:** Use linear gradients (45-degree angle) transitioning from Indigo to Violet to represent "Intelligence" or "Active AI" states.
- **Accents:** Cyan is used sparingly for success states or specialized data visualizations to maintain a high-tech feel.
- **Borders:** All borders on dark surfaces should use a semi-transparent White (opacity 10-15%) or a subtle Slate-700 to maintain a "milled" look.

## Typography

This design system employs a dual-typeface strategy to balance character with utility. 

**Outfit** is used for headlines and display text. Its geometric yet soft construction provides a modern, premium feel that distinguishes the brand from standard corporate tools.

**Inter** is the workhorse for body copy, data tables, and labels. It ensures maximum legibility in complex data environments. High-level labels (Level: `label-md`) should always be set in uppercase with increased letter-spacing to denote structural hierarchy.

## Layout & Spacing

The layout follows a **Fluid Grid** system within a 1440px max-width container. A 12-column grid is standard for desktop, collapsing to 8 columns for tablet and 4 columns for mobile.

- **Rhythm:** An 8px base unit drives all spacing decisions. Large sections should be separated by 40px or 64px to allow the "glass" elements room to breathe.
- **Safe Areas:** On desktop, use generous 40px outer margins to maintain a premium, editorial feel. 
- **Density:** While enterprise tools often trend toward high density, this system prioritizes "white space" (or "dark space") to reduce cognitive load during complex HR workflows.

## Elevation & Depth

Hierarchy is established through **Tonal Layering** and **Backdrop Blurs**.

1.  **Floor:** Zinc-950 (the base canvas).
2.  **Surface:** Slate-900 with a 1px border (Slate-800).
3.  **Glass (Floating):** Semi-transparent Slate-800/60 with a 24px Backdrop Blur and a 1px "highlight" top border (White 20%).
4.  **Shadows:** Shadows are rarely used for "lift." Instead, use **Glows**. Active elements or primary cards should have a subtle Indigo outer glow (blur: 20px, opacity: 15%) rather than a traditional black shadow.

## Shapes

The shape language is refined and consistent. A "Rounded" (0.5rem) base is used for standard interactive elements like buttons and input fields. 

Larger containers and cards use `rounded-xl` (1.5rem) to soften the professional aesthetic and emphasize the modern, approachable nature of the AI. Elements should never be fully sharp (0px), as it conflicts with the "human" aspect of HR.

## Components

- **Buttons:** Primary buttons use the Indigo-to-Violet gradient with white text. Secondary buttons are "ghost" style: Slate-800 background with a 1px Slate-700 border.
- **AI Insights Cards:** These must feature the Glassmorphism effect—translucent background, heavy backdrop blur, and a 1px border that glows slightly when hovered.
- **Input Fields:** Deep Zinc-950 background with a subtle 1px border. On focus, the border transitions to Indigo and a soft Indigo outer glow appears.
- **Chips/Badges:** Small, pill-shaped elements with low-opacity fills (e.g., Indigo 10% fill with Indigo 100% text) for status indicators.
- **Data Visualizations:** Charts should use vibrant, glowing lines against the dark background. Avoid solid fills; use gradients that fade into the background color.
- **Navigation:** A sleek left-hand sidebar using a slightly lighter Slate than the floor to create distinct vertical hierarchy.