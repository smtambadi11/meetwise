# MeetWise - UML Use Case Diagram & Analysis

## 1. USE CASE DIAGRAM (Text Representation)

```
                                    ┌─────────────────────────────────┐
                                    │      MeetWise System            │
                                    └─────────────────────────────────┘
                                              │
                ┌─────────────────────────────┼─────────────────────────────┐
                │                             │                             │
        ┌───────▼────────┐          ┌─────────▼──────────┐       ┌──────────▼───────┐
        │   User/Member  │          │   Meeting Owner    │       │   Administrator  │
        └────────────────┘          └────────────────────┘       └───────────────────┘
                │                            │                           │
                │                            │                           │
        ┌───────┴─────────────────────────────┴───────────────────────────┴─────────┐
        │                                                                             │
        │  ┌──────────────────────────────────────────────────────────────────────┐  │
        │  │                                                                      │  │
        │  │              PRIMARY USE CASES (Video Conferencing)                 │  │
        │  │                                                                      │  │
        │  └───────────┬──────────────────────────┬──────────────────┬───────────┘  │
        │              │                          │                  │              │
        │         ┌────▼────┐             ┌─────▼──────┐      ┌────▼─────┐        │
        │         │  Sign In │             │Schedule    │      │Join      │        │
        │         │   / Sign │             │Meeting     │      │Meeting   │        │
        │         │    Up    │             │            │      │          │        │
        │         └────┬────┘             └──────┬──────┘      └────┬─────┘        │
        │              │                         │                   │              │
        │         ┌────▼──────────────────────────────────────────────▼─────┐      │
        │         │                                                        │      │
        │         │          Create/Access Personal Meeting Room           │      │
        │         │                                                        │      │
        │         └────┬──────────────────────────────────────────────┬────┘      │
        │              │                                              │           │
        │         ┌────▼────────┐              ┌──────────────┐     │           │
        │         │  Start Video │              │  Screen     │     │           │
        │         │  Conference  │              │  Share      │     │           │
        │         └────┬────────┘              └──────┬───────┘     │           │
        │              │                             │              │           │
        │         ┌────▼──────────────┬──────────────▼────────┐     │           │
        │         │                   │                       │     │           │
        │         │         ┌─────────▼─────────┐             │     │           │
        │         │         │ Record Meeting    │             │     │           │
        │         │         └────────┬──────────┘             │     │           │
        │         │                  │                        │     │           │
        │         │         ┌────────▼───────────┐            │     │           │
        │         │         │ End Call           │            │     │           │
        │         │         └────────────────────┘            │     │           │
        │         │                                           │     │           │
        │         └─────────────────────────────────────────┬─┘     │           │
        │                                                   │       │           │
        │                                                   │       │           │
        │  ┌──────────────────────────────────────────────────────────────────┐  │
        │  │                                                                  │  │
        │  │         SECONDARY USE CASES (Meeting Intelligence)              │  │
        │  │                                                                  │  │
        │  └───┬──────────────────────────────────┬─────────────────────┬───┘  │
        │      │                                  │                     │       │
        │  ┌───▼──────────┐            ┌─────────▼────────┐     ┌─────▼──────┐ │
        │  │Upload Audio/ │            │View Meeting      │     │Download    │ │
        │  │Video File    │            │Transcription     │     │Report      │ │
        │  │              │            │                  │     │(PDF/DOCX)  │ │
        │  └───┬──────────┘            └────────┬─────────┘     └────┬───────┘ │
        │      │                                │                    │         │
        │      │                                │                    │         │
        │  ┌───▼──────────────────┬─────────────▼────────┬──────────▼───────┐ │
        │  │                      │                      │                  │ │
        │  │  Automatic           │  Speaker            │  Generate        │ │
        │  │  Transcription       │  Identification      │  AI Summary      │ │
        │  │  (Whisper)           │  (Diarization)       │  (BART)          │ │
        │  │                      │                      │                  │ │
        │  └──────────────────────┴──────────────────────┴──────────────────┘ │
        │                                                                       │
        └───────────────────────────────────────────────────────────────────────┘
```

---

## 2. DETAILED USE CASE DESCRIPTIONS

### 2.1 User Authentication Use Cases

#### UC-01: Sign In
- **Actor:** User
- **Precondition:** User has account or is registered
- **Main Flow:**
  1. User navigates to sign-in page
  2. User enters email/password or selects OAuth provider
  3. System validates credentials with Clerk
  4. User gains access to dashboard
- **Postcondition:** User authenticated and logged in
- **Alternative Flow:** OAuth login via Google/GitHub

#### UC-02: Sign Up
- **Actor:** New User
- **Precondition:** User is not registered
- **Main Flow:**
  1. User navigates to sign-up page
  2. User provides email and password
  3. System validates input and creates account via Clerk
  4. User receives confirmation
- **Postcondition:** New user account created and authenticated
- **Alternative Flow:** Sign up via OAuth

---

### 2.2 Meeting Management Use Cases

#### UC-03: Schedule Meeting
- **Actor:** Meeting Owner
- **Precondition:** User is authenticated
- **Main Flow:**
  1. User clicks "Schedule Meeting"
  2. User enters meeting title, date, time, participants
  3. System stores meeting details
  4. System generates unique meeting ID and shareable link
  5. System sends invitations to participants
- **Postcondition:** Meeting scheduled and participants notified
- **Alternative Flow:** Quick meeting setup

#### UC-04: Join Meeting
- **Actor:** User
- **Precondition:** Meeting exists and user has link/ID
- **Main Flow:**
  1. User enters meeting ID or clicks shared link
  2. System validates meeting existence
  3. User enters personal meeting room
  4. System initializes video/audio setup
- **Postcondition:** User joins meeting
- **Error Handling:** Invalid ID, meeting expired, access denied

#### UC-05: Create Personal Meeting Room
- **Actor:** User
- **Precondition:** User is authenticated
- **Main Flow:**
  1. User navigates to "Personal Room"
  2. System generates persistent room URL
  3. User can share URL with others
  4. Multiple users can join anytime
- **Postcondition:** Personal room created with shareable link
- **Special Notes:** Permanent, reusable room

#### UC-06: Access Previous Meetings
- **Actor:** User
- **Precondition:** User has attended meetings
- **Main Flow:**
  1. User navigates to "Previous" section
  2. System retrieves list of past meetings
  3. User selects meeting to view details
  4. User can view recordings or transcripts
- **Postcondition:** Meeting history displayed
- **Data Shown:** Date, participants, duration, recordings

#### UC-07: View Upcoming Meetings
- **Actor:** User
- **Precondition:** User has scheduled meetings
- **Main Flow:**
  1. User navigates to "Upcoming" section
  2. System displays scheduled meetings
  3. User can join, edit, or cancel meetings
  4. User receives reminders
- **Postcondition:** Upcoming meetings displayed
- **Alternative:** One-click join for imminent meetings

---

### 2.3 Video Conference Use Cases

#### UC-08: Start Video Conference
- **Actor:** User
- **Precondition:** User is in meeting room
- **Main Flow:**
  1. System initializes Stream.io video SDK
  2. User allows microphone/camera access
  3. Video/audio streams established
  4. Meeting room is active with participants
- **Postcondition:** Video conference active
- **Alternative:** Join audio-only

#### UC-09: Screen Share
- **Actor:** Participant
- **Precondition:** Video conference is active
- **Main Flow:**
  1. User clicks "Share Screen" button
  2. User selects screen/window to share
  3. System broadcasts screen to all participants
  4. Participants can see shared screen
  5. User stops screen sharing when done
- **Postcondition:** Screen sharing active/inactive
- **Performance Note:** Real-time streaming

#### UC-10: Record Meeting
- **Actor:** Meeting Owner
- **Precondition:** Video conference active
- **Main Flow:**
  1. User clicks "Record" button
  2. System starts recording video/audio streams
  3. Recording indicator shown to participants
  4. Meeting is recorded until stopped
  5. Recording saved to cloud storage
- **Postcondition:** Meeting recording saved
- **Compliance:** User consent before recording
- **Storage:** Cloud or local backup

#### UC-11: End Meeting
- **Actor:** Any Participant / Meeting Owner
- **Precondition:** Video conference is active
- **Main Flow:**
  1. User clicks "End Call" button
  2. System terminates video/audio streams
  3. Meeting ends for all participants (if owner)
  4. System saves meeting metadata
  5. System generates default summary
- **Postcondition:** Meeting ended
- **Data Saved:** Duration, participants, recordings

---

### 2.4 Transcription & Intelligence Use Cases

#### UC-12: Upload Audio/Video File
- **Actor:** User
- **Precondition:** User is on transcription page
- **Main Flow:**
  1. User drags/drops or browses audio/video file
  2. System validates file type (MP3, WAV, MP4, etc.)
  3. User enters meeting title (optional)
  4. User clicks upload
  5. File sent to backend for processing
- **Postcondition:** File uploaded and processing started
- **File Types:** MP3, WAV, FLAC, MP4, WebM
- **Max Size:** 500MB (configurable)
- **Alternative:** Real-time transcription during meeting

#### UC-13: Automatic Transcription
- **Actor:** System
- **Precondition:** Audio file uploaded
- **Main Flow:**
  1. Backend receives audio file
  2. System extracts audio stream
  3. Faster-Whisper model processes audio
  4. Full transcript generated with timestamps
  5. Results sent back to frontend
- **Postcondition:** Transcript available
- **Processing Time:** 5-30 minutes (depends on file length)
- **Accuracy:** ~95% (depends on audio quality)
- **Model:** Faster-Whisper (OpenAI Whisper optimized)

#### UC-14: Speaker Identification (Diarization)
- **Actor:** System
- **Precondition:** Transcription completed
- **Main Flow:**
  1. System receives audio and transcript
  2. PyAnnote model analyzes speaker segments
  3. Speakers identified and labeled (SPEAKER_00, SPEAKER_01, etc.)
  4. Timestamps assigned to each speaker segment
  5. Speaker data returned with transcript
- **Postcondition:** Speakers identified in transcript
- **Accuracy:** Depends on speaker clarity
- **Max Speakers:** Typically 4-8 reliably identified
- **Auth Required:** Hugging Face token (HF_TOKEN)

#### UC-15: View Meeting Transcription
- **Actor:** User
- **Precondition:** Transcription completed
- **Main Flow:**
  1. System displays transcript with speaker labels
  2. Speakers color-coded for easy identification
  3. Timestamps shown for each segment
  4. User can search/filter transcript
  5. Auto-scroll to latest segment during processing
- **Postcondition:** Transcript visible and searchable
- **UI Features:** Color-coded speakers, timestamps, search
- **Interactivity:** Click to jump to timestamp

#### UC-16: Generate AI Summary
- **Actor:** System
- **Precondition:** Transcript available
- **Main Flow:**
  1. System prepares transcript text
  2. BART model (facebook/bart-large-cnn) processes text
  3. Key points extracted and summarized
  4. Summary generated (2-3 paragraphs)
  5. Summary displayed to user
- **Postcondition:** AI summary available
- **Model:** facebook/bart-large-cnn (abstractive summarization)
- **Length:** Approximately 30% of original transcript
- **Quality:** Context-aware, key point focused

#### UC-17: Download Report (PDF)
- **Actor:** User
- **Precondition:** Transcript and summary generated
- **Main Flow:**
  1. User clicks "Download PDF" button
  2. System generates PDF using jsPDF (client-side)
  3. PDF includes: title, date, transcript, summary
  4. File downloaded to user's device
- **Postcondition:** PDF report downloaded
- **Format:** Professional with headers/footers
- **Processing:** Client-side (instant)
- **File Name:** `{MeetingTitle}_transcription.pdf`

#### UC-18: Download Report (DOCX)
- **Actor:** User
- **Precondition:** Transcript and summary generated
- **Main Flow:**
  1. User clicks "Download DOCX" button
  2. Request sent to backend
  3. System generates DOCX using python-docx
  4. File created with formatted content
  5. File sent to user for download
- **Postcondition:** DOCX report downloaded
- **Format:** Microsoft Word compatible
- **Processing:** Server-side (1-5 seconds)
- **Editable:** Yes, users can edit after download
- **File Name:** `{MeetingTitle}_transcription.docx`

#### UC-19: Download Report (TXT)
- **Actor:** User
- **Precondition:** Transcript and summary generated
- **Main Flow:**
  1. User clicks "Download TXT" button
  2. System creates text file with transcript + summary
  3. File generated in plain text format
  4. File downloaded to user's device
- **Postcondition:** TXT report downloaded
- **Format:** Plain text (universal compatibility)
- **Processing:** Client-side (instant)
- **File Name:** `{MeetingTitle}_transcription.txt`

#### UC-20: Customize Meeting Title
- **Actor:** User
- **Precondition:** User on transcription page
- **Main Flow:**
  1. User enters meeting title in input field
  2. Title auto-updates as user types
  3. Title used in all generated reports
  4. Title saved with transcript data
- **Postcondition:** Meeting title customized
- **Default:** "Meeting"
- **Impact:** Affects report naming and metadata

---

### 2.5 System Monitoring Use Cases

#### UC-21: Check Backend Health
- **Actor:** Frontend / User
- **Precondition:** None
- **Main Flow:**
  1. Frontend periodically pings /health endpoint
  2. Backend responds with status
  3. Status indicator updated in UI
  4. User sees green (healthy) or red (disconnected)
- **Postcondition:** Health status displayed
- **Frequency:** Every 30 seconds
- **UI Location:** Transcription page top
- **States:** Green (healthy), Red (error), Yellow (checking)

#### UC-22: View System Status
- **Actor:** User
- **Precondition:** User on application
- **Main Flow:**
  1. User sees backend status indicator
  2. Green box = backend operational
  3. Red box = backend not responding
  4. Hover shows error details
- **Postcondition:** System status visible
- **Color Coding:** 
  - 🟢 Green = Connected
  - 🔴 Red = Failed
  - 🟡 Yellow = Checking

---

## 3. ACTOR DESCRIPTION

### 3.1 User / Member
- **Description:** Regular user of the MeetWise platform
- **Goals:**
  - Join scheduled meetings
  - Create personal meeting rooms
  - Access meeting recordings
  - Get transcriptions and summaries
- **Characteristics:** Can join meetings, upload files, download reports
- **System Access:** Read/execute access primarily

### 3.2 Meeting Owner
- **Description:** User who schedules/initiates meetings
- **Goals:**
  - Schedule and manage meetings
  - Record meetings
  - Control meeting settings
  - Share meeting links
- **Characteristics:** Can schedule, record, end meetings
- **System Access:** Full control over owned meetings

### 3.3 Administrator
- **Description:** System administrator (future enhancement)
- **Goals:**
  - Monitor system health
  - Manage users and access
  - View system logs
  - Configure system settings
- **Characteristics:** Full system access
- **System Access:** Complete administrative privileges (planned)

### 3.4 System (Backend)
- **Description:** Automated processes
- **Functions:**
  - Transcribe audio files
  - Perform speaker diarization
  - Generate summaries
  - Align transcripts
  - Generate reports
- **Interactions:** Async processing, no human intervention

---

## 4. USE CASE RELATIONSHIPS

### 4.1 Include Relationships (Mandatory Sub-Use Cases)
```
UC-03 (Schedule Meeting) 
  ├─ UC-04 (Join Meeting)
  └─ UC-11 (End Meeting)

UC-04 (Join Meeting)
  ├─ UC-08 (Start Video Conference)
  ├─ UC-09 (Screen Share)
  ├─ UC-10 (Record Meeting)
  └─ UC-11 (End Meeting)

UC-12 (Upload File)
  ├─ UC-13 (Automatic Transcription)
  ├─ UC-14 (Speaker Identification)
  ├─ UC-16 (Generate AI Summary)
  └─ UC-15 (View Transcription)

UC-15 (View Transcription)
  ├─ UC-17 (Download PDF)
  ├─ UC-18 (Download DOCX)
  └─ UC-19 (Download TXT)
```

### 4.2 Extend Relationships (Optional Enhancements)
```
UC-08 (Start Video Conference)
  └─ Extends UC-09 (Screen Share) - optional
  └─ Extends UC-10 (Record Meeting) - optional

UC-12 (Upload File)
  └─ Extends UC-20 (Customize Title) - optional
```

### 4.3 Generalization Relationships
```
UC-17 (Download PDF)
UC-18 (Download DOCX)  ──┬──> UC (Download Report) [Abstract]
UC-19 (Download TXT)    ┘
```

---

## 5. SYSTEM BOUNDARIES

### 5.1 In-Scope Use Cases
- Video conferencing (Stream.io)
- Meeting scheduling
- Audio/video uploads
- Transcription processing
- Speaker identification
- AI summarization
- Report generation
- User authentication

### 5.2 Out-of-Scope (Future Enhancement)
- Real-time transcription during meetings
- Advanced analytics
- Meeting recording storage management
- User permission management
- Notification system
- Integration with calendar systems

---

## 6. USE CASE PRIORITY & IMPLEMENTATION PHASES

### Phase 1: Core (MVP)
- UC-01: Sign In/Sign Up
- UC-08: Start Video Conference
- UC-11: End Meeting
- UC-12: Upload Audio/Video
- UC-13: Automatic Transcription
- UC-14: Speaker Identification
- UC-15: View Transcription
- UC-16: Generate AI Summary

### Phase 2: Enhancement
- UC-03: Schedule Meeting
- UC-04: Join Meeting
- UC-05: Personal Meeting Room
- UC-17/18/19: Download Reports
- UC-21: Check Backend Health

### Phase 3: Advanced (Future)
- UC-09: Screen Share
- UC-10: Record Meeting
- UC-06: Access Previous Meetings
- UC-07: View Upcoming Meetings
- UC-22: View System Status

---

## 7. USE CASE MATRIX

| Use Case | Priority | Complexity | Status | Actor | Precondition |
|----------|----------|-----------|--------|-------|--------------|
| UC-01 Sign In | HIGH | Low | Complete | User | None |
| UC-02 Sign Up | HIGH | Low | Complete | User | None |
| UC-03 Schedule | MEDIUM | Medium | Planned | Owner | Authenticated |
| UC-04 Join Meeting | HIGH | Medium | Complete | User | Meeting ID |
| UC-05 Personal Room | MEDIUM | Low | Complete | User | Authenticated |
| UC-06 View Previous | LOW | Low | Planned | User | Meetings exist |
| UC-07 View Upcoming | LOW | Low | Planned | User | Scheduled meetings |
| UC-08 Start Video | HIGH | High | Complete | User | In meeting |
| UC-09 Screen Share | MEDIUM | High | Planned | User | Video active |
| UC-10 Record | MEDIUM | High | Planned | Owner | Video active |
| UC-11 End Call | HIGH | Low | Complete | Any | In meeting |
| UC-12 Upload | HIGH | Medium | Complete | User | On trans page |
| UC-13 Transcribe | HIGH | High | Complete | System | File uploaded |
| UC-14 Diarize | HIGH | High | Complete | System | Audio available |
| UC-15 View Trans | HIGH | Low | Complete | User | Trans ready |
| UC-16 Summarize | HIGH | High | Complete | System | Trans ready |
| UC-17 Download PDF | HIGH | Medium | Complete | User | Report ready |
| UC-18 Download DOCX | HIGH | Medium | Complete | User | Report ready |
| UC-19 Download TXT | HIGH | Low | Complete | User | Report ready |
| UC-20 Title | MEDIUM | Low | Complete | User | On trans page |
| UC-21 Health Check | MEDIUM | Low | Complete | System | Always |
| UC-22 View Status | LOW | Low | Complete | User | On page |

---

## 8. CRITICAL SUCCESS FACTORS

1. **Reliability** - Video streaming without interruption
2. **Accuracy** - Transcription accuracy > 90%
3. **Performance** - Transcription < 30 minutes for 1-hour audio
4. **Usability** - Simple UI for non-technical users
5. **Scalability** - Support multiple concurrent meetings
6. **Security** - End-to-end encryption for sensitive data
7. **Availability** - 99% uptime for core services

---

## 9. RISK MITIGATION

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|-----------|
| Transcription errors | Medium | High | Use multiple models, validation |
| Speaker diarization failure | Medium | Medium | Manual override option |
| Audio quality issues | High | Medium | Clear upload requirements |
| Large file processing | Medium | High | Async queue, chunking |
| Backend unavailability | Low | High | Health monitoring, fallback UI |
| Network latency | Medium | Medium | Progressive streaming |

---

## 10. CONCLUSION

The MeetWise Use Case Diagram encompasses 22 primary use cases across four main functional areas:
1. **User Authentication** (2 use cases)
2. **Meeting Management** (5 use cases)
3. **Video Conferencing** (4 use cases)
4. **Transcription & Intelligence** (9 use cases)
5. **System Monitoring** (2 use cases)

These use cases provide a comprehensive blueprint for system development, testing, and validation. The phased approach ensures MVP delivery while maintaining roadmap clarity for future enhancements.

---

**Document Version:** 1.0  
**Last Updated:** November 19, 2025  
**Project:** MeetWise - Video Conferencing with Meeting Intelligence
