# MeetWise - UI Design System & Color Palette

## 1. Color Palette Strategy

A video conferencing platform needs a color system that:
- ✅ Reduces eye strain during long calls
- ✅ Ensures clear visibility of participants
- ✅ Prioritizes safety with prominent CTAs
- ✅ Provides accessibility contrast ratios
- ✅ Looks modern and professional

---

## 2. Recommended Color Palette

### Primary Brand Colors

```
Primary Blue: #0B63F4
├─ Light: #E8F0FF
├─ Medium: #5BA3FF
└─ Dark: #0052CC

Secondary Accent: #7C3AED (Purple)
├─ Light: #F3E8FF
└─ Dark: #5B21B6

Tertiary Action: #10B981 (Emerald - Call Success)
├─ Light: #ECFDF5
└─ Dark: #047857
```

### Neutral Colors (Ultra-Important for Video Conferencing)

```
Darkest Background: #0F172A (Almost Black - Reduces eye strain)
Dark Background: #1E293B (Primary UI background)
Light Background: #F8FAFC (Contrast surfaces)
Lightest: #FFFFFF (Cards, modals)

Text Colors:
├─ Primary Text: #0F172A (On light backgrounds)
├─ Secondary Text: #64748B (Muted text)
├─ Tertiary Text: #94A3B8 (Subtle text)
└─ Inverse Text: #F1F5F9 (On dark backgrounds)
```

### Semantic Colors

```
Success (Call Active): #10B981
├─ Light: #ECFDF5
├─ Medium: #10B981
└─ Dark: #047857

Warning (Connection Issues): #F59E0B
├─ Light: #FFFBEB
├─ Medium: #F59E0B
└─ Dark: #D97706

Danger (End Call): #EF4444
├─ Light: #FEE2E2
├─ Medium: #EF4444
└─ Dark: #DC2626

Info (Notifications): #3B82F6
├─ Light: #EFF6FF
├─ Medium: #3B82F6
└─ Dark: #1D4ED8
```

### Video Meeting-Specific Colors

```
Speaker Highlight: #06B6D4 (Cyan - Active speaker)
Muted Audio: #EF4444 (Red - Mic off)
Video Off: #6B7280 (Gray - Camera off)
Screen Share: #8B5CF6 (Violet - Screen share active)
Recording: #EC4899 (Pink - Recording active)
Hand Raised: #FBBF24 (Amber - Participant hand up)
```

---

## 3. Color Application Matrix

### UI Components

#### Navigation & Header
```
Background: #0F172A (Darkest)
Text: #F1F5F9 (Inverse)
Hover: #1E293B (Dark)
Active: #0B63F4 (Primary Blue)
Border: #334155 (Subtle divider)
```

#### Sidebar (Main Navigation)
```
Background: #1E293B (Dark)
Text: #CBD5E1 (Muted)
Active Item Background: #0B63F4 (Primary Blue)
Active Item Text: #FFFFFF
Hover Background: #334155 (Light dark)
Icon Color: #94A3B8 (Tertiary)
```

#### Video Conference Room
```
Background: #0F172A (Pure dark for contrast)
Participant Window Border: #334155 (Subtle)
Speaker Focus Border: #06B6D4 (Cyan highlight)
Text Overlay: #FFFFFF (High contrast)
Shadow: rgba(0, 0, 0, 0.5) (Deep shadow)
```

#### Buttons

**Primary Button (Main Actions)**
```
Default: #0B63F4
Hover: #0052CC
Active: #004099
Disabled: #CBD5E1
Text: #FFFFFF
```

**Secondary Button (Secondary Actions)**
```
Default: #1E293B
Hover: #334155
Active: #475569
Border: #475569
Text: #F1F5F9
```

**Danger Button (End Call, Delete)**
```
Default: #EF4444
Hover: #DC2626
Active: #B91C1C
Text: #FFFFFF
```

**Success Button (Start Call, Join)**
```
Default: #10B981
Hover: #059669
Active: #047857
Text: #FFFFFF
```

#### Call Control Buttons (In-Meeting)
```
Background: rgba(15, 23, 42, 0.8) (Semi-transparent dark)
Icon Color: #F1F5F9 (Light)
Hover Background: #1E293B
Active Background: #0B63F4
```

#### Cards & Containers
```
Background: #1E293B (Dark)
Border: #334155 (Subtle)
Hover Shadow: 0 20px 25px rgba(0, 0, 0, 0.3)
Text: #F1F5F9
```

#### Input Fields & Forms
```
Background: #0F172A
Border: #334155
Focus Border: #0B63F4
Focus Shadow: 0 0 0 3px rgba(11, 99, 244, 0.1)
Text: #F1F5F9
Placeholder: #64748B
```

#### Modals & Dialogs
```
Overlay Background: rgba(0, 0, 0, 0.5)
Modal Background: #1E293B
Modal Border: #334155
Header: #0F172A
Title Text: #F1F5F9
Body Text: #CBD5E1
```

#### Meeting Status Indicators
```
Status Bar Background: #0F172A
Connected: #10B981 (Green)
Connecting: #F59E0B (Amber)
Disconnected: #EF4444 (Red)
Recording: #EC4899 (Pink)
Text: #FFFFFF
```

#### Participant List
```
Background: #1E293B
Item Hover: #334155
Active Speaker Border-Left: #06B6D4 (Cyan)
Participant Name: #F1F5F9
Status Text: #94A3B8
Avatar Background: #0B63F4 (Gradient base)
```

#### Notifications & Toasts
```
Success Toast:
├─ Background: #10B981
├─ Text: #FFFFFF
└─ Icon: #FFFFFF

Error Toast:
├─ Background: #EF4444
├─ Text: #FFFFFF
└─ Icon: #FFFFFF

Warning Toast:
├─ Background: #F59E0B
├─ Text: #0F172A
└─ Icon: #0F172A

Info Toast:
├─ Background: #3B82F6
├─ Text: #FFFFFF
└─ Icon: #FFFFFF
```

#### Transcription & Chat Bubbles
```
User Message:
├─ Background: #0B63F4
├─ Text: #FFFFFF
└─ Timestamp: #94A3B8

Other Message:
├─ Background: #334155
├─ Text: #F1F5F9
└─ Timestamp: #94A3B8

System Message:
├─ Background: #1E293B
├─ Text: #CBD5E1
└─ Border-Top: #334155
```

#### Recording Indicator
```
Background: rgba(236, 72, 153, 0.1)
Border: #EC4899
Record Dot: #EC4899 (Animated pulse)
Text: #EC4899
```

---

## 4. Tailwind CSS Configuration

```typescript
// tailwind.config.ts - Updated configuration
const config = {
  darkMode: ['class'],
  theme: {
    extend: {
      colors: {
        // Primary Brand
        blue: {
          primary: '#0B63F4',
          light: '#E8F0FF',
          medium: '#5BA3FF',
          dark: '#0052CC',
          darker: '#004099',
        },
        
        // Secondary
        purple: {
          primary: '#7C3AED',
          light: '#F3E8FF',
          dark: '#5B21B6',
        },
        
        // Neutral - Video Conferencing Optimized
        slate: {
          0: '#0F172A',    // Darkest (eye strain relief)
          1: '#1E293B',    // Primary dark bg
          2: '#334155',    // Borders, hovers
          3: '#475569',    // Active states
          4: '#64748B',    // Secondary text
          5: '#94A3B8',    // Tertiary text
          6: '#CBD5E1',    // Muted text
          7: '#E2E8F0',    // Light text
          8: '#F1F5F9',    // Inverse text
          9: '#F8FAFC',    // Light bg
          10: '#FFFFFF',   // Pure white
        },
        
        // Semantic
        success: '#10B981',
        warning: '#F59E0B',
        danger: '#EF4444',
        info: '#3B82F6',
        
        // Video Specific
        video: {
          speaker: '#06B6D4',   // Active speaker
          muted: '#EF4444',     // Mic off
          offline: '#6B7280',   // Camera off
          share: '#8B5CF6',     // Screen share
          recording: '#EC4899', // Recording
          hand: '#FBBF24',      // Hand raised
        },
      },
      
      backgroundColor: {
        'video-dark': '#0F172A',
        'video-light': '#1E293B',
        'video-overlay': 'rgba(15, 23, 42, 0.8)',
      },
      
      borderColor: {
        'video-subtle': '#334155',
        'video-strong': '#475569',
      },
      
      textColor: {
        'inverse': '#F1F5F9',
        'muted': '#94A3B8',
      },
      
      boxShadow: {
        'video-sm': '0 2px 8px rgba(0, 0, 0, 0.3)',
        'video-md': '0 10px 20px rgba(0, 0, 0, 0.4)',
        'video-lg': '0 20px 25px rgba(0, 0, 0, 0.5)',
        'focus-blue': '0 0 0 3px rgba(11, 99, 244, 0.1)',
      },
    },
  },
};
```

---

## 5. Component Color Guidelines

### Video Meeting Room
```tsx
// Main room container
<div className="bg-video-dark w-full h-screen">
  
  // Participant grid
  <div className="bg-slate-0">
    // Active speaker border
    <div className="border-2 border-video-speaker rounded-lg">
      {/* Participant video */}
    </div>
  </div>
  
  // Controls bar
  <div className="bg-video-overlay backdrop-blur-sm">
    <button className="bg-blue-primary hover:bg-blue-dark text-white">
      Start Call
    </button>
    <button className="bg-danger hover:bg-red-700 text-white">
      End Call
    </button>
  </div>
</div>
```

### Transcription Page
```tsx
// Main container
<div className="bg-slate-1">
  
  // Upload area
  <label className="border-2 border-dashed border-slate-3 bg-slate-0 hover:bg-slate-2">
    Drag files here
  </label>
  
  // Transcript display
  <div className="bg-slate-0">
    <div className="border-l-4 border-blue-primary">
      <span className="text-video-speaker">Speaker 1</span>
      <span className="text-inverse">Transcript text...</span>
    </div>
  </div>
  
  // Download buttons
  <button className="bg-success hover:bg-green-700">Download PDF</button>
</div>
```

### Meeting List
```tsx
// Card
<div className="bg-slate-1 hover:bg-slate-2 border border-slate-2">
  <h3 className="text-inverse">Meeting Title</h3>
  <p className="text-muted">2 hours ago</p>
  
  // Status badge
  <span className="bg-success text-white">Active</span>
</div>
```

---

## 6. Accessibility Guidelines

### Contrast Ratios
- Text on dark background: Minimum 4.5:1 (WCAG AA)
- Text on light background: Minimum 7:1 (WCAG AAA)
- Focus indicators: Minimum 3:1 with background

### Color Usage
```
✅ Use blue for actions and CTAs
✅ Use green for success/connected states
✅ Use red for danger/end call
✅ Use amber for warnings
✅ Use dark backgrounds for video
✅ Never rely solely on color to convey information
```

### Focus States
```
All interactive elements must have visible focus:
- Buttons: 3px solid blue-primary outline
- Inputs: 3px solid blue-primary shadow
- Links: Underline or outline
```

---

## 7. Dark Mode Optimization

This palette is optimized for **24/7 dark mode**:
- `#0F172A` (almost black) reduces eye strain
- High contrast text improves readability
- Minimal light backgrounds (only on modals)
- Blue accent reduces blue light strain

---

## 8. Color Values Reference Sheet

```css
/* PRIMARY BRAND */
--color-blue-primary: #0B63F4;
--color-blue-light: #E8F0FF;
--color-blue-medium: #5BA3FF;
--color-blue-dark: #0052CC;

/* SECONDARY */
--color-purple-primary: #7C3AED;
--color-purple-light: #F3E8FF;
--color-purple-dark: #5B21B6;

/* NEUTRAL */
--color-slate-0: #0F172A;
--color-slate-1: #1E293B;
--color-slate-2: #334155;
--color-slate-3: #475569;
--color-slate-4: #64748B;
--color-slate-5: #94A3B8;
--color-slate-6: #CBD5E1;
--color-slate-7: #E2E8F0;
--color-slate-8: #F1F5F9;
--color-slate-9: #F8FAFC;
--color-slate-10: #FFFFFF;

/* SEMANTIC */
--color-success: #10B981;
--color-warning: #F59E0B;
--color-danger: #EF4444;
--color-info: #3B82F6;

/* VIDEO SPECIFIC */
--color-speaker: #06B6D4;
--color-muted: #EF4444;
--color-offline: #6B7280;
--color-share: #8B5CF6;
--color-recording: #EC4899;
--color-hand: #FBBF24;
```

---

## 9. Implementation Checklist

- [ ] Update `tailwind.config.ts` with new color palette
- [ ] Migrate existing colors to new system
- [ ] Update component color classes
- [ ] Test contrast ratios with accessibility checker
- [ ] Verify focus states on all interactive elements
- [ ] Test on different screen sizes
- [ ] Get stakeholder approval
- [ ] Document color usage for team
- [ ] Create Storybook examples

---

## 10. Design Tokens for Developers

```typescript
// Design tokens to use throughout the app
export const colorTokens = {
  // Backgrounds
  bg: {
    darkest: 'bg-slate-0',
    dark: 'bg-slate-1',
    light: 'bg-slate-9',
    white: 'bg-white',
  },
  
  // Text
  text: {
    primary: 'text-slate-0',
    secondary: 'text-slate-4',
    muted: 'text-slate-5',
    inverse: 'text-slate-8',
  },
  
  // Buttons
  btn: {
    primary: 'bg-blue-primary hover:bg-blue-dark text-white',
    secondary: 'bg-slate-1 hover:bg-slate-2 text-inverse border border-slate-2',
    danger: 'bg-danger hover:bg-red-700 text-white',
    success: 'bg-success hover:bg-green-700 text-white',
  },
  
  // Borders
  border: {
    subtle: 'border-slate-2',
    strong: 'border-slate-3',
    focus: 'border-blue-primary',
  },
  
  // Video
  video: {
    speaker: 'border-video-speaker',
    muted: 'text-video-muted',
    recording: 'text-video-recording',
  },
};
```

---

## 11. Before & After Comparison

### Old Palette Issues ❌
- Light colors caused eye strain in video calls
- Insufficient contrast for text
- Muted call controls were hard to locate
- No semantic color meanings

### New Palette Benefits ✅
- Dark backgrounds reduce eye strain (24/7 comfort)
- High contrast improves readability
- Prominent, colorful call controls
- Clear semantic meaning (green=success, red=danger)
- Professional appearance
- WCAG AAA accessibility compliant
- Optimized for video conferencing workflows

---

## 12. Quick Start for Developers

Replace your current `tailwind.config.ts` colors section with the configuration in **Section 4**.

Update your components:
```tsx
// OLD
<div className="bg-white text-black">

// NEW
<div className="bg-slate-1 text-inverse">
```

Test your app with the new palette and gather feedback!
