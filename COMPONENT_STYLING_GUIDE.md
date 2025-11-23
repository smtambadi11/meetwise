# MeetWise - UI Component Styling Guide

## Component Color Reference

This guide provides copy-paste ready Tailwind classes for all MeetWise components.

---

## 1. Navigation & Header

### Main Navbar
```tsx
<nav className="fixed z-50 w-full bg-slate-1 border-b border-video-subtle px-6 py-4">
  {/* Logo and branding */}
  <div className="flex items-center gap-1">
    {/* Logo */}
    <p className="text-2xl font-extrabold text-slate-8">MeetWise</p>
  </div>

  {/* User menu */}
  <div className="flex items-center gap-5">
    {/* UserButton component */}
  </div>
</nav>
```

### Sidebar Navigation
```tsx
<section className="sticky left-0 top-0 flex h-screen w-[264px] flex-col justify-between bg-slate-1 p-6 pt-28 text-slate-8">
  <div className="flex flex-1 flex-col gap-6">
    {sidebarLinks.map((item) => {
      const isActive = pathname === item.route;
      return (
        <Link
          href={item.route}
          className={cn(
            'flex gap-4 items-center p-4 rounded-lg transition-colors',
            isActive
              ? 'bg-blue-primary text-white'
              : 'text-slate-6 hover:bg-slate-2 hover:text-slate-8'
          )}
        >
          <Image src={item.imgURL} alt={item.label} width={24} height={24} />
          <p className="text-lg font-semibold">{item.label}</p>
        </Link>
      );
    })}
  </div>
</section>
```

---

## 2. Video Meeting Room

### Main Room Container
```tsx
<section className="relative h-screen w-full bg-slate-0 text-slate-8 pt-4">
  <div className="relative flex size-full items-center justify-center">
    <div className="flex size-full max-w-[1000px] items-center">
      <PaginatedGridLayout />
    </div>
  </div>

  {/* Video Controls Bar */}
  <div className="fixed bottom-0 flex w-full items-center justify-center gap-5 bg-video-overlay backdrop-blur-md py-4">
    <CallControls onLeave={() => router.push('/')} />

    {/* Layout Selector */}
    <div className="flex items-center">
      <DropdownMenuTrigger className="cursor-pointer rounded-2xl bg-slate-0/80 px-4 py-2 hover:bg-slate-2 transition-colors">
        <LayoutList size={20} className="text-slate-8" />
      </DropdownMenuTrigger>
    </div>

    {/* Participants Button */}
    <button
      onClick={() => setShowParticipants((prev) => !prev)}
      className="cursor-pointer rounded-2xl bg-slate-0/80 px-4 py-2 hover:bg-slate-2 transition-colors"
    >
      <Users size={20} className="text-slate-8" />
    </button>

    {/* End Call Button */}
    <button className="rounded-2xl bg-danger px-6 py-2 text-white hover:bg-red-700 transition-colors font-semibold">
      End Call
    </button>
  </div>
</section>
```

### Participant Grid
```tsx
<div className="grid grid-cols-2 gap-3 w-full h-full bg-slate-0">
  {participants.map((participant) => (
    <div
      key={participant.id}
      className={cn(
        'relative rounded-lg overflow-hidden ring-2 transition-all',
        isActiveSpeaker
          ? 'ring-video-speaker ring-offset-2 ring-offset-slate-0'
          : 'ring-slate-2 hover:ring-slate-3'
      )}
    >
      {/* Participant video */}
      {participant.isScreenSharing && (
        <div className="absolute top-2 right-2 bg-video-share text-white px-3 py-1 rounded-full text-xs font-semibold">
          🖥️ Sharing
        </div>
      )}

      {/* Muted indicator */}
      {participant.isMuted && (
        <div className="absolute bottom-2 left-2 bg-video-muted text-white rounded-full p-2">
          <MicOff size={16} />
        </div>
      )}

      {/* Name badge */}
      <div className="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-slate-0/80 to-transparent py-2 px-3">
        <p className="text-slate-8 text-sm font-semibold">{participant.name}</p>
      </div>
    </div>
  ))}
</div>
```

---

## 3. Meeting List Components

### Meeting Card
```tsx
<div className="group bg-slate-1 border border-slate-2 rounded-lg overflow-hidden hover:border-slate-3 hover:shadow-video-md transition-all cursor-pointer">
  {/* Thumbnail */}
  <div className="aspect-video bg-slate-0 relative overflow-hidden">
    {meetingImage && (
      <Image src={meetingImage} alt={title} fill className="object-cover" />
    )}
    
    {/* Badge */}
    {isPreviousMeeting ? (
      <div className="absolute top-2 right-2 bg-slate-3/80 text-slate-8 px-3 py-1 rounded-full text-xs font-semibold">
        Ended
      </div>
    ) : (
      <div className="absolute top-2 right-2 bg-success/90 text-white px-3 py-1 rounded-full text-xs font-semibold">
        Upcoming
      </div>
    )}
  </div>

  {/* Content */}
  <div className="p-4">
    <h3 className="text-slate-8 font-semibold text-lg mb-2">{title}</h3>
    <p className="text-slate-5 text-sm mb-4">{date}</p>

    {/* Actions */}
    <div className="flex gap-2">
      <button className="flex-1 bg-blue-primary hover:bg-blue-dark text-white py-2 rounded-lg font-semibold transition-colors">
        Join
      </button>
      {!isPreviousMeeting && (
        <button className="px-4 py-2 bg-slate-2 hover:bg-slate-3 text-slate-8 rounded-lg transition-colors">
          <MoreVertical size={18} />
        </button>
      )}
    </div>
  </div>
</div>
```

### Meeting List Grid
```tsx
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 p-6 bg-slate-0 min-h-screen">
  {calls && calls.length > 0 ? (
    calls.map((meeting) => <MeetingCard key={meeting.id} {...meeting} />)
  ) : (
    <div className="col-span-full flex flex-col items-center justify-center py-12">
      <VideoOff size={48} className="text-slate-5 mb-4" />
      <p className="text-slate-5 text-lg">{noCallsMessage}</p>
    </div>
  )}
</div>
```

---

## 4. Call Controls & Buttons

### Call Control Button Group
```tsx
<div className="flex items-center justify-center gap-4 bg-video-overlay backdrop-blur-md rounded-full px-6 py-3 border border-slate-2">
  {/* Microphone Toggle */}
  <button
    onClick={toggleMic}
    className={cn(
      'rounded-full p-3 transition-colors',
      isMicOn
        ? 'bg-slate-2 hover:bg-slate-3 text-slate-8'
        : 'bg-video-muted text-white hover:bg-red-700'
    )}
    title={isMicOn ? 'Mute' : 'Unmute'}
  >
    {isMicOn ? <Mic size={20} /> : <MicOff size={20} />}
  </button>

  {/* Camera Toggle */}
  <button
    onClick={toggleCamera}
    className={cn(
      'rounded-full p-3 transition-colors',
      isCameraOn
        ? 'bg-slate-2 hover:bg-slate-3 text-slate-8'
        : 'bg-video-offline text-white hover:bg-gray-600'
    )}
  >
    {isCameraOn ? <Video size={20} /> : <VideoOff size={20} />}
  </button>

  {/* Screen Share */}
  <button
    onClick={toggleScreenShare}
    className={cn(
      'rounded-full p-3 transition-colors',
      isScreenSharing
        ? 'bg-video-share text-white hover:bg-purple-700'
        : 'bg-slate-2 hover:bg-slate-3 text-slate-8'
    )}
  >
    <Share2 size={20} />
  </button>

  {/* End Call - Prominent */}
  <div className="h-8 w-px bg-slate-2" /> {/* Separator */}

  <button
    onClick={endCall}
    className="rounded-full p-3 bg-video-muted text-white hover:bg-red-700 transition-colors hover:shadow-focus-blue-strong"
  >
    <Phone size={20} className="rotate-135" />
  </button>
</div>
```

### Primary Action Buttons
```tsx
// Start Meeting Button
<button className="bg-success hover:bg-green-700 text-white px-8 py-3 rounded-lg font-semibold transition-all hover:shadow-video-md active:scale-95">
  Start Meeting
</button>

// Schedule Meeting Button
<button className="bg-blue-primary hover:bg-blue-dark text-white px-8 py-3 rounded-lg font-semibold transition-all hover:shadow-video-md active:scale-95">
  Schedule Meeting
</button>

// Join Meeting Button
<button className="bg-info hover:bg-blue-700 text-white px-8 py-3 rounded-lg font-semibold transition-all hover:shadow-video-md active:scale-95">
  Join Meeting
</button>

// End Call Button
<button className="bg-danger hover:bg-red-700 text-white px-8 py-3 rounded-lg font-semibold transition-all hover:shadow-video-md active:scale-95">
  End Call
</button>
```

---

## 5. Forms & Inputs

### Input Field
```tsx
<div className="space-y-2">
  <label className="text-sm font-semibold text-slate-8">Meeting Title</label>
  <input
    type="text"
    placeholder="Enter meeting title..."
    className="w-full px-4 py-3 bg-slate-0 border border-slate-2 rounded-lg text-slate-8 placeholder:text-slate-5 focus:border-blue-primary focus:ring-2 focus:ring-blue-primary/20 outline-none transition-all"
  />
</div>
```

### Text Area
```tsx
<div className="space-y-2">
  <label className="text-sm font-semibold text-slate-8">Description</label>
  <textarea
    placeholder="Enter meeting description..."
    rows={4}
    className="w-full px-4 py-3 bg-slate-0 border border-slate-2 rounded-lg text-slate-8 placeholder:text-slate-5 focus:border-blue-primary focus:ring-2 focus:ring-blue-primary/20 outline-none transition-all resize-none"
  />
</div>
```

### Checkbox
```tsx
<label className="flex items-center gap-3 cursor-pointer">
  <input
    type="checkbox"
    className="w-5 h-5 bg-slate-0 border border-slate-2 rounded cursor-pointer checked:bg-blue-primary checked:border-blue-primary focus:ring-2 focus:ring-blue-primary/20"
  />
  <span className="text-slate-8 font-medium">Allow participants to share screen</span>
</label>
```

### Select Dropdown
```tsx
<select className="w-full px-4 py-3 bg-slate-0 border border-slate-2 rounded-lg text-slate-8 focus:border-blue-primary focus:ring-2 focus:ring-blue-primary/20 outline-none transition-all appearance-none cursor-pointer">
  <option>Select an option...</option>
  <option>Option 1</option>
  <option>Option 2</option>
</select>
```

---

## 6. Modals & Dialogs

### Meeting Modal
```tsx
<Dialog open={isOpen} onOpenChange={onClose}>
  <DialogContent className="flex w-full max-w-[520px] flex-col gap-6 border-slate-2 bg-slate-1 px-6 py-9 text-slate-8">
    <div className="flex flex-col gap-6">
      {image && (
        <div className="flex justify-center">
          <div className="w-18 h-18 rounded-full bg-blue-primary/20 flex items-center justify-center">
            <Image src={image} alt="icon" width={72} height={72} />
          </div>
        </div>
      )}

      <h1 className="text-3xl font-bold leading-tight">{title}</h1>

      {children}

      <button className="bg-blue-primary hover:bg-blue-dark text-white font-semibold py-3 rounded-lg transition-colors focus:ring-2 focus:ring-focus-blue outline-none">
        {buttonText || 'Proceed'}
      </button>
    </div>
  </DialogContent>
</Dialog>
```

---

## 7. Status Indicators

### Backend Health Status
```tsx
<div className="mb-4 rounded-lg border border-green-600/50 bg-success/10 p-4 text-success">
  <p className="text-sm font-bold">✅ Backend API Connected</p>
</div>

// Error state
<div className="mb-4 rounded-lg border border-danger/50 bg-danger/10 p-4 text-danger">
  <p className="text-sm font-bold">⚠️ Backend API Connection Failed</p>
  <p className="text-xs text-danger/80">Make sure backend is running on port 8000</p>
</div>

// Loading state
<div className="mb-4 rounded-lg border border-warning/50 bg-warning/10 p-4 text-warning">
  <p className="text-sm font-medium">🔄 Checking backend connection...</p>
</div>
```

### Recording Indicator
```tsx
<div className="flex items-center gap-2 bg-video-recording/20 border border-video-recording rounded-full px-4 py-2">
  <div className="w-3 h-3 rounded-full bg-video-recording animate-pulse-record"></div>
  <span className="text-video-recording font-semibold text-sm">Recording</span>
</div>
```

### Meeting Status Badge
```tsx
// Active/Connected
<span className="inline-flex items-center gap-2 bg-success/20 text-success px-3 py-1 rounded-full text-xs font-semibold">
  <div className="w-2 h-2 rounded-full bg-success animate-pulse"></div>
  Active
</span>

// Connecting
<span className="inline-flex items-center gap-2 bg-warning/20 text-warning px-3 py-1 rounded-full text-xs font-semibold">
  <div className="w-2 h-2 rounded-full bg-warning animate-pulse"></div>
  Connecting
</span>

// Disconnected
<span className="inline-flex items-center gap-2 bg-danger/20 text-danger px-3 py-1 rounded-full text-xs font-semibold">
  <div className="w-2 h-2 rounded-full bg-danger"></div>
  Disconnected
</span>
```

---

## 8. Notifications & Toasts

### Success Toast
```tsx
<div className="fixed bottom-4 right-4 bg-success text-white px-6 py-4 rounded-lg shadow-video-lg flex items-center gap-3 max-w-md">
  <CheckCircle size={20} />
  <div>
    <p className="font-semibold">Success</p>
    <p className="text-sm">Your meeting has been scheduled successfully.</p>
  </div>
</div>
```

### Error Toast
```tsx
<div className="fixed bottom-4 right-4 bg-danger text-white px-6 py-4 rounded-lg shadow-video-lg flex items-center gap-3 max-w-md">
  <AlertCircle size={20} />
  <div>
    <p className="font-semibold">Error</p>
    <p className="text-sm">Failed to join meeting. Please try again.</p>
  </div>
</div>
```

### Warning Toast
```tsx
<div className="fixed bottom-4 right-4 bg-warning text-slate-0 px-6 py-4 rounded-lg shadow-video-lg flex items-center gap-3 max-w-md">
  <AlertTriangle size={20} />
  <div>
    <p className="font-semibold">Warning</p>
    <p className="text-sm">Your connection is unstable.</p>
  </div>
</div>
```

### Info Toast
```tsx
<div className="fixed bottom-4 right-4 bg-info text-white px-6 py-4 rounded-lg shadow-video-lg flex items-center gap-3 max-w-md">
  <Info size={20} />
  <div>
    <p className="font-semibold">Info</p>
    <p className="text-sm">Meeting recording has started.</p>
  </div>
</div>
```

---

## 9. Transcription Page Components

### Upload Area
```tsx
<label
  ref={uploadAreaRef}
  className={cn(
    'border-2 border-dashed rounded-lg p-12 text-center cursor-pointer transition-all',
    isUploadHovered
      ? 'border-blue-primary bg-blue-primary/5'
      : 'border-slate-2 bg-slate-0 hover:border-slate-3'
  )}
  onDragOver={() => setIsUploadHovered(true)}
  onDragLeave={() => setIsUploadHovered(false)}
>
  <input type="file" accept="audio/*,video/*" hidden onChange={handleFileChange} />
  <div className="flex flex-col items-center gap-3">
    <Upload size={32} className={isUploadHovered ? 'text-blue-primary' : 'text-slate-5'} />
    <p className="text-slate-8 font-semibold">Drop your audio or video file here</p>
    <p className="text-slate-5 text-sm">or click to browse</p>
  </div>
</label>
```

### Progress Bar
```tsx
<div className="space-y-2">
  <div className="flex justify-between items-center">
    <p className="text-slate-8 text-sm font-semibold">Processing...</p>
    <p className="text-slate-5 text-sm">{progress}%</p>
  </div>
  <div className="w-full h-2 bg-slate-2 rounded-full overflow-hidden">
    <div
      className="h-full bg-gradient-to-r from-blue-primary to-blue-medium transition-all duration-300"
      style={{ width: `${progress}%` }}
    />
  </div>
</div>
```

### Transcript Display
```tsx
<div className="space-y-4 bg-slate-0 rounded-lg p-6 max-h-96 overflow-y-auto">
  {transcriptData.map((item, index) => (
    <div key={index} className="border-l-4 border-blue-primary pl-4 space-y-2">
      <div className="flex items-center justify-between">
        <span className="text-video-speaker font-bold">{getSpeakerName(item.speaker)}</span>
        <span className="text-slate-5 text-xs">{formatTime(item.start)}</span>
      </div>
      <p className="text-slate-8 leading-relaxed">{item.text}</p>
    </div>
  ))}
</div>
```

### Summary Panel
```tsx
<div className="bg-slate-1 border border-slate-2 rounded-lg p-6 space-y-4">
  <h2 className="text-lg font-bold text-slate-8">AI Summary</h2>
  <p className="text-slate-6 leading-relaxed">{summary}</p>

  <div className="flex gap-3 pt-4">
    <button className="flex-1 bg-blue-primary hover:bg-blue-dark text-white py-2 rounded-lg font-semibold transition-colors">
      Download PDF
    </button>
    <button className="flex-1 bg-slate-2 hover:bg-slate-3 text-slate-8 py-2 rounded-lg font-semibold transition-colors">
      Download DOCX
    </button>
    <button className="flex-1 bg-slate-2 hover:bg-slate-3 text-slate-8 py-2 rounded-lg font-semibold transition-colors">
      Download TXT
    </button>
  </div>
</div>
```

---

## 10. Participant List

### Participant Item
```tsx
<div className="flex items-center justify-between p-3 hover:bg-slate-2 rounded-lg transition-colors cursor-pointer border-l-2 border-transparent hover:border-video-speaker">
  {/* Avatar */}
  <div className="flex items-center gap-3">
    <div className="w-10 h-10 rounded-full bg-gradient-to-br from-blue-primary to-purple-primary flex items-center justify-center">
      <span className="text-white text-sm font-bold">{participantInitial}</span>
    </div>

    {/* Info */}
    <div className="flex-1">
      <p className="text-slate-8 font-semibold text-sm">{participant.name}</p>
      <p className="text-slate-5 text-xs">
        {isActiveSpeaker ? 'Speaking' : 'Listening'}
      </p>
    </div>
  </div>

  {/* Status Icons */}
  <div className="flex items-center gap-2">
    {participant.isMuted && (
      <MicOff size={16} className="text-video-muted" title="Muted" />
    )}
    {!participant.videEnabled && (
      <VideoOff size={16} className="text-video-offline" title="Camera off" />
    )}
    {participant.isScreenSharing && (
      <Share2 size={16} className="text-video-share" title="Sharing screen" />
    )}
  </div>
</div>
```

---

## 11. Quick Copy-Paste Classes

```typescript
// Background colors
bg-slate-0      // Video dark (eye strain relief)
bg-slate-1      // Primary dark background
bg-slate-9      // Light background
bg-white        // Pure white

// Text colors
text-slate-8    // Primary inverse text (on dark)
text-slate-6    // Muted text
text-slate-5    // Tertiary text
text-inverse    // Alias for slate-8
text-muted      // Alias for slate-5

// Interactive states
bg-blue-primary / hover:bg-blue-dark
bg-success / hover:bg-green-700
bg-danger / hover:bg-red-700

// Borders
border-slate-2
border-video-subtle
border-blue-primary (focus)

// Shadows
shadow-video-md
shadow-video-lg
shadow-focus-blue

// Animations
animate-pulse
animate-pulse-record
animate-glow
```

---

## 12. Implementation Checklist

- [ ] Copy new `tailwind.config.ts` to project
- [ ] Update all component classes in NavBar
- [ ] Update MeetingRoom video display
- [ ] Update call control buttons
- [ ] Update meeting cards
- [ ] Update transcription page
- [ ] Update modals and dialogs
- [ ] Update status indicators
- [ ] Test accessibility with axe DevTools
- [ ] Verify contrast ratios (minimum 4.5:1)
- [ ] Test on mobile, tablet, desktop
- [ ] Get design review approval
- [ ] Document color tokens for team
