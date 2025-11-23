# MeetWise - Video Conferencing Platform UI Design Rules

## 🎬 Design Principles for Video Conferencing Platforms

### 1. **The Golden Rules of Video UI Design**

#### Rule 1: Content First, UI Secondary
```
Video content is the primary focus - minimize UI presence
├─ Hide controls when not needed (auto-hide after 3 seconds)
├─ Use transparent/semi-transparent overlays
├─ Only show essential controls during calls
└─ Make UI fade into background
```

#### Rule 2: Accessibility for Extended Use
```
Users may be on video 8+ hours daily
├─ Dark mode MANDATORY (not optional)
├─ Zero eye strain - use #0F172A as primary background
├─ Reduce blue light exposure
├─ No flashing or rapid animations
└─ Font minimum 14px, line-height minimum 1.5
```

#### Rule 3: Status Clarity > Aesthetics
```
Users need to know their status at a glance
├─ Visual indicator + text label (not just color)
├─ Large, prominent indicators
├─ Immediate feedback for all actions
├─ Clear "what just happened" messages
└─ Recording indicator always visible
```

#### Rule 4: One-Click Critical Actions
```
Essential controls must be immediate
├─ End Call - single click, always visible
├─ Mute/Unmute - single click, status obvious
├─ Camera On/Off - single click, status obvious
├─ Share Screen - single click
└─ Never require confirmation dialogs for toggling
```

#### Rule 5: Safety Over Cleverness
```
Predictable behavior builds confidence
├─ Red = dangerous (end call, delete)
├─ Green = safe (start, join, record)
├─ Blue = information (scheduled, upcoming)
├─ Never use unexpected color meanings
└─ Standard button behaviors (no custom interactions)
```

---

## 🎨 Color Palette Design Rules

### Primary Color Rules

```
RULE: Use Blue #0B63F4 for:
├─ "Join" buttons
├─ "Start" buttons
├─ Primary CTAs
├─ Active navigation items
├─ Focus states
└─ Links and actions

NEVER use blue for:
├─ Destructive actions
├─ Warnings
├─ Errors
└─ Cancel/close
```

### Danger Color Rules

```
RULE: Use Red #EF4444 for:
├─ "End Call" button - MUST be red
├─ "Leave" button - MUST be red
├─ Error states
├─ Disconnected status
└─ Mic muted indicator

WCAG AAA Compliant: Yes
Meaning: Stop/Danger/Urgent
Emotion: Clear warning
```

### Success Color Rules

```
RULE: Use Green #10B981 for:
├─ "Connected" status
├─ "Call Active" indicator
├─ "Start Meeting" button
├─ Recording active (alt: pink)
└─ Permission granted states

WCAG AAA Compliant: Yes
Meaning: OK/Go/Safe
Emotion: Reassurance
```

### Warning Color Rules

```
RULE: Use Amber #F59E0B for:
├─ "Connecting..." status
├─ Connection unstable warning
├─ Limited bandwidth notice
├─ Hand raised indicator
└─ Network issues

WCAG AAA Compliant: Yes (with dark text)
Meaning: Attention/Caution
Emotion: Need awareness
```

### Video-Specific Color Rules

```
Active Speaker: Cyan #06B6D4
├─ Highlight border around video
├─ Draw attention without harshness
├─ Prevents eye strain
└─ Highly visible

Mic Off: Red #EF4444
├─ Same as danger
├─ Immediately understandable
└─ No ambiguity

Camera Off: Gray #6B7280
├─ Neutral color
├─ Not alarming
├─ Easily overlooked (intentional)
└─ Participant may be on audio only

Screen Share: Violet #8B5CF6
├─ Distinct from all other states
├─ Immediately recognizable
└─ Secondary priority indicator

Recording: Pink #EC4899
├─ Animated/pulsing effect
├─ Cannot be missed
├─ Legal compliance visibility
└─ Should feel "always on" and aware
```

---

## 🖼️ Component Design Rules

### Navigation Bar
```
RULE 1: Top Navigation Must Be Minimal
├─ Logo/branding on left
├─ User menu on right
├─ Nothing else
└─ Background: Slate 1 (#1E293B)

RULE 2: Keep Height Reasonable
├─ Desktop: 64px maximum
├─ Mobile: 56px maximum
├─ Responsive: Collapses to hamburger at <768px
└─ Never overlap video content

RULE 3: Always Visible
├─ Never hide during calls
├─ Acts as app anchor point
├─ Contains exit/home button
└─ Easy access to user profile
```

### Call Controls Bar
```
RULE 1: Auto-Hide During Calls (Best Practice)
├─ Show on mouse move / touch
├─ Hide after 3 seconds of inactivity
├─ Always visible on mobile
├─ Never fully disappear - at least indicator visible

RULE 2: Horizontal Layout (Center Bottom)
├─ Microphone / Camera / Screen Share (left group)
├─ Separator
├─ End Call (right, prominent red)
└─ Never place end call mixed with others

RULE 3: Button Sizing
├─ Minimum 48px (touch target)
├─ Circular buttons preferred for video context
├─ 12-16px icons
└─ Spacing: 16px between button groups

RULE 4: States Must Be Clear
├─ Default: Icon on gray background
├─ Toggled On: Icon on colored background
├─ Toggled Off: Icon on red/gray background
├─ Disabled: Icon on darker gray, reduced opacity
└─ Text label optional (not required)

RULE 5: Background Treatment
├─ Semi-transparent dark: rgba(15, 23, 42, 0.8)
├─ Backdrop blur for modern look
├─ Soft shadow below
├─ Border optional (subtle only)
└─ Never solid opaque
```

### Video Container
```
RULE 1: Participant Videos
├─ Border: 2-3px when active speaker
├─ Color: Cyan #06B6D4
├─ No border for inactive participants
├─ 1px subtle border acceptable (#334155)

RULE 2: Grid Layout
├─ Responsive grid (1-4 per row)
├─ Equal sizing preferred
├─ Maintain aspect ratio
├─ Padding/gap: 8-12px
└─ Background: Pure black #0F172A

RULE 3: Name Badges
├─ Overlay on bottom of video
├─ Gradient background (dark bottom)
├─ White text, bold font
├─ Always readable over video
└─ Include speaker indicator if applicable

RULE 4: Status Indicators (On Video)
├─ Top-right corner: Recording indicator
├─ Top-left corner: Muted indicator
├─ Bottom-left corner: Camera off indicator
├─ Use semi-transparent backgrounds
└─ 16-20px icons
```

### Participant List Sidebar
```
RULE 1: Visibility
├─ Desktop: Always visible or easily accessible
├─ Mobile: Drawer or modal (not sidebar)
├─ Show active speaker highlighted
├─ Sort: Active speaker first, then active, then all

RULE 2: Participant Item Design
├─ Avatar (32-40px circle)
├─ Name + status
├─ Status icons (muted, camera off, sharing)
├─ Hover state: bg-slate-2
├─ Active speaker: left border highlight (cyan)

RULE 3: Actions
├─ Hover reveal optional: remove audio, more options
├─ No confirmation dialogs for common actions
├─ Quick access to controls
└─ Mobile: tap for details

RULE 4: Sizing
├─ Desktop sidebar: 260-300px wide
├─ Mobile drawer: 90% width
├─ List items: 48-56px height
└─ Scrollable if many participants
```

### Meeting List (Previous/Upcoming)
```
RULE 1: Card Design
├─ Background: Slate 1 (#1E293B)
├─ Border: 1px Slate 2 (#334155)
├─ Rounded corners: 8-12px
├─ Hover shadow: shadow-video-md
└─ Padding: 16px

RULE 2: Card Content
├─ Thumbnail/preview image
├─ Title (bold, truncate 2 lines)
├─ Date/time (smaller text)
├─ Status badge (top-right)
└─ Call-to-action button

RULE 3: Status Badges
├─ Upcoming: Success green
├─ Active: Danger red with pulse
├─ Ended: Slate gray
├─ Recording: Pink with pulse
└─ Position: Absolute top-right

RULE 4: Grid Layout
├─ Desktop: 3-column grid
├─ Tablet: 2-column grid
├─ Mobile: 1-column (full width)
├─ Gap: 24px
└─ Padding: 24px container
```

### Transcription Upload Area
```
RULE 1: Upload Zone
├─ Border: 2px dashed Slate 2 (#334155)
├─ Hover state: Border becomes Blue Primary
├─ Hover background: Light blue overlay
├─ Cursor: pointer
├─ Rounded: 8px
└─ Padding: 48px vertical, 64px horizontal

RULE 2: Upload Messaging
├─ Primary text: "Drop your audio/video file here"
├─ Secondary text: "or click to browse"
├─ Icon: Upload arrow, 32px
├─ When hovering: Show additional info
└─ When dragging: Highlight with blue border

RULE 3: Progress Indicator
├─ Progress bar: 4px height
├─ Gradient: Blue Primary to Blue Medium
├─ Percentage text: Right side
├─ Status text: "Processing..." or file name
└─ Smooth animation (300ms duration)

RULE 4: Error States
├─ Invalid file type: Warning text below upload
├─ Color: Red #EF4444
├─ Icon: Warning triangle
├─ Message: "Please upload audio or video file"
└─ Clear/dismissible after success
```

### Transcript Display
```
RULE 1: Speaker Identification
├─ Speaker label: Cyan #06B6D4, bold
├─ Name or "Speaker 1", "Speaker 2"
├─ Left border: 4px Cyan
├─ Padding-left: 16px
└─ Timestamp: Right-aligned, muted text

RULE 2: Transcript Text
├─ Font: 14-16px, line-height 1.6
├─ Color: Slate 8 (#F1F5F9)
├─ Spacing between segments: 12-16px
├─ Container: Slate 0 (#0F172A) background
└─ Padding: 24px
└─ Rounded: 8px
└─ Scrollable area: max-height 400px

RULE 3: Text Selection
├─ Highlighted text: Blue Primary background
├─ Hover: Slightly darker
├─ Copy-friendly: Full text selectable
└─ Mobile: Long-press to select

RULE 4: Timestamps
├─ Format: MM:SS
├─ Color: Slate 5 (#94A3B8)
├─ Font-size: 12px
├─ Position: Top-right or inline
└─ Clickable: Jump to video position (if integrated)
```

### Summary & Report Section
```
RULE 1: Summary Panel
├─ Background: Slate 1 (#1E293B)
├─ Border: 1px Slate 2 (#334155)
├─ Rounded: 8px
├─ Padding: 24px
└─ Max-width: 100% (full width on mobile)

RULE 2: Summary Content
├─ Title: "AI Summary", bold 18px
├─ Content: 14-16px, line-height 1.6
├─ Color: Slate 8 (#F1F5F9)
├─ Scrollable if long
└─ Copy button: Optional but helpful

RULE 3: Action Buttons
├─ Three download buttons (PDF, DOCX, TXT)
├─ Equal width (flex: 1)
├─ Spacing: 12px between buttons
├─ Primary button: Blue Primary
├─ Secondary buttons: Slate 2
├─ Min-height: 48px
└─ Font: Bold, 14px

RULE 4: Loading State
├─ Skeleton loader OR spinner
├─ Smooth fade-in when ready
├─ Maintain layout space (no jump)
└─ Duration: 1-3 seconds typical
```

---

## 🎯 Layout Design Rules

### Desktop Layout (1920px+)
```
┌─────────────────────────────────────────────┐
│  NAVBAR (64px)                              │
├──────────┬──────────────────────────────────┤
│          │                                  │
│SIDEBAR   │  MAIN CONTENT AREA               │
│264px     │                                  │
│          │  - Video conferencing            │
│          │  - Meeting list                  │
│          │  - Transcription                 │
│          │                                  │
│          │                                  │
└──────────┴──────────────────────────────────┘
```

### Tablet Layout (768px - 1024px)
```
┌──────────────────────────┐
│ NAVBAR (56px) [≡]        │
├──────────────────────────┤
│                          │
│  MAIN CONTENT (Full)     │
│                          │
│  Sidebar: Drawer/Modal   │
│                          │
└──────────────────────────┘
```

### Mobile Layout (< 768px)
```
┌──────────────────────────┐
│ NAVBAR (56px) [≡]        │
├──────────────────────────┤
│                          │
│  MAIN CONTENT            │
│  Full Width              │
│  Single Column           │
│                          │
│  Controls: Bottom        │
│  Horizontal Scroll       │
│                          │
└──────────────────────────┘
```

---

## 🎬 Video Call Experience Rules

### Rule: Full Screen Priority
```
MUST:
├─ Full-screen option always available
├─ F key toggles fullscreen
├─ ESC exits fullscreen
├─ Mobile: Default near full-screen
└─ Maintain aspect ratio

MUST NOT:
├─ Hide exit button in fullscreen
├─ Make exit difficult to find
├─ Show intrusive watermarks
└─ Block any critical info
```

### Rule: Connection Status Visibility
```
MUST SHOW:
├─ "Connected" - Green indicator
├─ "Connecting..." - Amber spinner
├─ "Reconnecting..." - Amber spinner
├─ "Disconnected" - Red indicator
└─ Network quality (bars: 1-5)

PLACEMENT:
├─ Top-right corner during call
├─ Or: Status bar at bottom
├─ Never hide behind other elements
└─ Always text + icon
```

### Rule: Recording Indicator
```
MUST:
├─ Show "Recording" at all times when active
├─ Use pink #EC4899 with animation
├─ Pulsing effect (0.5-1 sec cycle)
├─ Display time elapsed: 00:05:23
├─ Position: Top-center or floating
├─ WCAG compliant: Notification sound + toast

MOBILE:
├─ Persistent notification in status bar
├─ Icon in call controls area
└─ Cannot be missed
```

### Rule: Mute State
```
AUDIO MUTED:
├─ Icon: Mic off / slash through mic
├─ Color: Red #EF4444
├─ Position: On video overlay (bottom-left)
├─ Size: 24-32px
├─ Text label: "You're muted" (optional)
└─ Visible from distance

AUDIO UNMUTED:
├─ Icon: Mic active (no slash)
├─ Color: Slate 8 (light)
├─ Only show if relevant (optional)
└─ Can be minimal
```

### Rule: Video State
```
VIDEO ON:
├─ No indicator needed (video visible)
├─ Natural state

VIDEO OFF:
├─ Icon: Camera off / slash through camera
├─ Color: Gray #6B7280
├─ Position: On video feed (usually center)
├─ Size: 48-64px
├─ Text: "Camera Off" (optional)
├─ Fallback: Solid color background
└─ Show participant name
```

---

## 🌈 Typography Rules

### Font Sizes
```
Hierarchy:
├─ H1 (Page title): 32px
├─ H2 (Section title): 24px
├─ H3 (Card title): 18px
├─ Body text: 14-16px (most important)
├─ Secondary text: 13-14px
├─ Small text (labels, timestamps): 12px
└─ Tiny text (hints, captions): 11px

RULE: Never smaller than 11px
RULE: Body text minimum 14px
RULE: Line-height minimum 1.5
```

### Font Weight
```
Video Conferencing Standard:
├─ Regular (400): Body text, descriptions
├─ Medium (500): Secondary labels
├─ Semibold (600): Card titles, button text
├─ Bold (700): Page titles, emphasis
└─ Never use very light (< 400) on dark backgrounds

WCAG Compliance:
├─ Large text (24px+): Can use Regular (400)
├─ Small text (< 18px): Use Semibold (600) minimum
└─ Reason: Video text must be readable at distance
```

### Color Usage
```
Text on Dark Background (Slate 0/1):
├─ Primary text: Slate 8 (#F1F5F9)
├─ Secondary text: Slate 6 (#CBD5E1)
├─ Muted text: Slate 5 (#94A3B8)
├─ Tertiary text: Slate 4 (#64748B)
└─ Never use: Slate 0-3

Links:
├─ Default: Blue Primary (#0B63F4)
├─ Hover: Underline + slightly lighter
├─ Visited: Purple (#7C3AED)
└─ WCAG AAA compliant: 7:1 ratio minimum

Warnings/Alerts:
├─ Success: Green text + icon
├─ Error: Red text + icon
├─ Warning: Amber text + icon
├─ Info: Blue text + icon
└─ Never color only - must have icon/text
```

---

## 🔔 Notification & Toast Rules

### Toast Position
```
Desktop: Bottom-right corner
├─ X-offset: 24px
├─ Y-offset: 24px
├─ Width: 360-400px max
└─ Z-index: 9999

Mobile: Bottom-center
├─ Y-offset: 24px
├─ Width: 90% (with 5% margin)
└─ Auto-dismiss: 4 seconds
```

### Toast Content
```
Structure:
├─ Icon (24px)
├─ Title (bold, 14px)
├─ Message (13px)
├─ Close button (X)
└─ Optional action button

Duration:
├─ Success: 3 seconds
├─ Error: 6 seconds
├─ Warning: 5 seconds
├─ Info: 4 seconds
└─ User can dismiss earlier

Stacking:
├─ Multiple toasts: Stack vertically
├─ Spacing: 12px between
├─ Max visible: 3-5 toasts
└─ Oldest: Fade out first
```

---

## ♿ Accessibility Rules (WCAG AA/AAA)

### Contrast Ratios
```
WCAG AAA (Strict) - REQUIRED for this app:
├─ Normal text: 7:1 minimum
├─ Large text (24px+): 4.5:1 minimum
├─ UI components: 3:1 minimum

Our Palette Compliance:
├─ Slate 8 on Slate 0: 17.5:1 ✅ Excellent
├─ Slate 8 on Slate 1: 15:1 ✅ Excellent
├─ Blue Primary on Slate 1: 6:1 ✅ Very Good
└─ Slate 5 on Slate 0: 4.9:1 ✅ Good
```

### Focus States
```
All interactive elements MUST have:
├─ Visible focus indicator
├─ 2-4px outline or ring
├─ Color: Blue Primary #0B63F4
├─ Cannot rely on color alone
└─ Tested with keyboard navigation

Example:
button:focus-visible {
  outline: 3px solid #0B63F4;
  outline-offset: 2px;
}
```

### Color Blindness
```
Red/Green Colorblind (8% of males):
├─ Don't rely on red/green alone
├─ Add icons/text/patterns
├─ Example: Not just "red button", but "END CALL" button with icon

Our Solution:
├─ Muted (red) + mic-off icon
├─ Camera (gray) + camera-off icon
├─ Recording (pink) + animated pulsing
└─ All statuses have icons + text labels
```

### Keyboard Navigation
```
Tab order:
├─ Logical flow (left-to-right, top-to-bottom)
├─ Skip to main content option
├─ Focus trap: Modal dialogs
└─ Escape closes modals

Keyboard Shortcuts:
├─ Space: Toggle mute/camera
├─ M: Mute audio
├─ V: Toggle camera
├─ S: Screen share
├─ Escape: End call
├─ ?: Show help
└─ Provide in-app help menu
```

### Screen Readers
```
ARIA Labels:
├─ <button aria-label="Mute microphone">
├─ <div role="status" aria-live="polite">
├─ <img alt="Recording active">
└─ aria-hidden for decorative icons

Live Regions:
├─ Status changes announced: "Disconnected"
├─ Participants joined: "John joined the call"
├─ Recording started: "Recording started"
└─ Connection quality: "Weak connection"
```

---

## 📱 Responsive Design Rules

### Breakpoints
```
Mobile:     < 768px   (phones)
Tablet:     768-1024px (tablets)
Desktop:    1024-1440px
Large:      1440-1920px
XL:         > 1920px

Video conferencing adjustment:
├─ Full-screen video: Desktop 1024px+
├─ Stacked on mobile (portrait)
├─ Side-by-side on landscape
└─ Controls always accessible
```

### Responsive Behavior
```
Mobile (< 768px):
├─ Single column layout
├─ Sidebar becomes drawer
├─ Buttons: Full width or large touch targets
├─ Video: 1 column, stacked
├─ Text: 16px minimum to prevent zoom
└─ Controls: Bottom, horizontal scroll if needed

Tablet (768-1024px):
├─ Optional sidebar (visible or drawer)
├─ 2-column video grid option
├─ Buttons: Can be narrower but 44px+ height
├─ Text: 14-16px
└─ Landscape: Consider 2 columns

Desktop (1024px+):
├─ Sidebar always visible (264px)
├─ Multi-column grids (3-4 videos)
├─ Participant list: Always visible or drawer
├─ Full-screen option common
└─ Text: Can be smaller (14px) if needed
```

---

## 🚀 Performance Rules

### Rendering Performance
```
MUST:
├─ Animate only GPU-accelerated properties (transform, opacity)
├─ 60 FPS minimum during calls
├─ Minimize repaints/reflows
├─ Lazy load below-fold content
└─ Debounce/throttle frequent events

Video rendering:
├─ Hardware accelerated
├─ Smooth frame rate
├─ No jank or stuttering
└─ Monitor with DevTools
```

### Color Animation Rules
```
Allowed (performant):
├─ Opacity changes
├─ Background color fade (200-300ms)
├─ Pulsing effects (low frequency)
└─ Glow effects

Avoid:
├─ Rapid color changes
├─ Multiple simultaneous animations
├─ High-frequency updates
└─ Anything that forces layout reflow
```

---

## ✅ Implementation Checklist

### Color Implementation
- [ ] All colors use new palette (#0F172A, #0B63F4, etc.)
- [ ] No hardcoded colors (use Tailwind classes)
- [ ] Color tokens defined in tailwind.config.ts
- [ ] CSS variables available as fallback

### Component Updates
- [ ] Navigation: New colors applied
- [ ] Video room: Dark background (#0F172A)
- [ ] Call controls: Updated button colors
- [ ] Meeting cards: New palette colors
- [ ] Transcription page: Upload area styled
- [ ] Modals: Proper contrast ratios

### Accessibility Testing
- [ ] Contrast ratios checked (minimum 4.5:1)
- [ ] Keyboard navigation works
- [ ] Focus states visible
- [ ] Screen reader compatible
- [ ] Color blindness tested
- [ ] WAVE accessibility audit passed
- [ ] axe DevTools zero violations

### Performance
- [ ] No color-related performance issues
- [ ] GPU-accelerated animations only
- [ ] 60 FPS maintained
- [ ] Lighthouse score: 90+

### Testing
- [ ] Desktop browsers (Chrome, Firefox, Safari, Edge)
- [ ] Mobile browsers (Safari, Chrome)
- [ ] Tablets (iPad, Android)
- [ ] Different lighting conditions
- [ ] Accessibility scanner tools
- [ ] User testing feedback

---

## 📚 Reference Documents

All files are in the MeetWise project root:
1. **UI_DESIGN_SYSTEM.md** - Complete design system
2. **COLOR_PALETTE_REFERENCE.md** - Color swatches and reference
3. **COMPONENT_STYLING_GUIDE.md** - Copy-paste ready styles
4. **tailwind.config.ts.new** - New Tailwind configuration

---

## 🎓 Key Takeaways

✅ **For Video Conferencing, Always:**
- Use dark backgrounds (#0F172A)
- High contrast text (7:1 minimum)
- Semantic colors (red=danger, green=success)
- Large, accessible buttons (48px+)
- Clear status indicators
- Auto-hide non-critical controls
- WCAG AAA compliance

✅ **Color Psychology:**
- Blue = Trust, Action (join, start)
- Green = Safety, Connected
- Red = Danger, Disconnect
- Cyan = Attention, Active speaker
- Pink = Alert, Recording

✅ **Never Compromise:**
- Legibility (fonts, contrast)
- Status clarity (always show state + icon)
- Accessibility (keyboard, screen readers)
- Responsiveness (mobile, tablet, desktop)
- Performance (smooth, no lag)

---

**Last Updated:** November 23, 2025
**Version:** 1.0
**Status:** Ready for Implementation
