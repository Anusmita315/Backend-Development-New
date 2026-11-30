# Assignment 1 — Notes / Todo App

## 1. Introduction

This assignment implements a Notes / Todo application using HTML, CSS, and JavaScript. The application stores notes in the browser using `localStorage`, so the notes remain available even after refreshing the page.

The application supports adding, displaying, editing, deleting, and completing notes.

## 2. Objectives

The main objectives of this assignment are:

- Build a functional Notes / Todo application.
- Store data using browser `localStorage`.
- Add new notes.
- Display saved notes when the page loads.
- Edit existing notes.
- Delete notes.
- Mark notes as completed or incomplete.
- Store creation and update timestamps.
- Maintain data after a browser refresh.

## 3. Technologies Used

- HTML5
- CSS3
- JavaScript
- Browser DOM
- Browser `localStorage`

## 4. Note Data Structure

Each note is stored as a JavaScript object with the following properties:

```javascript
{
    id: Date.now(),
    text: text,
    completed: false,
    createdAt: new Date().toISOString(),
    updatedAt: null
}

The properties are:
- id — uniquely identifies the note.
- text — stores the note content.
- completed — stores whether the note is completed.
- createdAt — stores the creation date and time.
- updatedAt — stores the latest update date and time.
5. Using localStorage
The application uses localStorage to save notes in the browser.

The getNotes() function retrieves the stored notes:
function getNotes() {
    const raw = localStorage.getItem("notes");
    return raw ? JSON.parse(raw) : [];
}

The saveNotes() function stores the notes:
function saveNotes(notes) {
    localStorage.setItem("notes", JSON.stringify(notes));
}

Since localStorage stores data as strings, JSON.stringify() is used when saving and JSON.parse() is used when retrieving the notes.
6. Add Note
The addNote() function creates a new note and adds it to the existing notes array.

Before saving, the input is trimmed and empty notes are rejected.

After creating the note, the updated array is saved to localStorage and the page is rendered again.
7. Display Notes
The renderNotes() function retrieves the saved notes and dynamically creates the note cards on the page.

If there are no notes, the application displays:
No notes yet. Add your first note!

Each note displays its text, creation time, update time if available, and action buttons.
8. Edit Note
The editNote() function finds a note using its id.

The user can enter new text through a prompt. The note's text and updatedAt properties are then updated.

The modified notes are saved back to localStorage.
9. Delete Note
The deleteNote() function removes the selected note using its id.

The remaining notes are saved again to localStorage and the interface is refreshed.
10. Complete / Incomplete
The application also provides a Complete button.

The toggleComplete() function changes the completed value between true and false.

When a note is completed, CSS applies a line-through effect to its text.

The button changes between:
- Complete
- Undo
11. HTML Injection Protection
The application includes an escapeHTML() function to safely display user-entered note text.
function escapeHTML(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}

This prevents HTML entered as note content from being interpreted as actual HTML.
12. Application Workflow
The basic workflow is:
User enters note
       ↓
JavaScript receives input
       ↓
Note object is created
       ↓
Note is added to notes array
       ↓
Data is converted to JSON
       ↓
Saved in localStorage
       ↓
renderNotes()
       ↓
Note appears on webpage

When the page is opened again:
Page loads
    ↓
getNotes()
    ↓
Read localStorage
    ↓
JSON.parse()
    ↓
renderNotes()
    ↓
Saved notes displayed

13. Data Persistence
The application does not store notes only in memory. It stores them in browser localStorage.

Therefore, notes remain available after:
- Refreshing the page.
- Closing and reopening the browser.
- Opening the application again in the same browser storage context.
14. Testing
The following functionality should be tested:
Add Note
Enter a note and click Add Note.

Expected result:
- A new note card appears.
- The note is stored in localStorage.
Refresh Persistence
Add a note and refresh the page.

Expected result:
- The previously saved note is still displayed.
Edit Note
Click Edit and change the note text.

Expected result:
- The note text changes.
- The updatedAt timestamp is updated.
Delete Note
Click Delete.

Expected result:
- The selected note disappears.
- It is removed from localStorage.
Complete Note
Click Complete.

Expected result:
- The note becomes crossed out.
- The button changes to Undo.
Empty Note
Try adding an empty note.

Expected result:
- The application displays an alert.
- No empty note is added.
15. Advantages
- Simple and easy to use.
- No backend server is required.
- Data is stored locally in the browser.
- CRUD operations are implemented.
- The interface updates dynamically.
- The application works without an internet connection after loading.
16. Limitations
Because the application uses browser localStorage:
- Data is limited to the browser environment.
- Notes are not automatically synchronized between different devices.
- There is no user authentication.
- There is no centralized database.
- Clearing browser storage can remove the saved notes.
17. Future Backend Expansion
The application can later be expanded into a full-stack application.

Instead of storing notes directly in localStorage, the frontend can communicate with a backend API.

For example:
Frontend
   ↓
HTTP / REST API
   ↓
Backend Server
   ↓
Database

Possible API endpoints could include:
GET    /api/notes
POST   /api/notes
PUT    /api/notes/:id
DELETE /api/notes/:id

A backend could provide:
- User accounts
- Authentication
- Centralized database storage
- Access from multiple devices
- API-based CRUD operations
localStorage could still be used as a frontend cache or for temporary/offline data.
18. Learning Outcomes
Through this assignment, the following concepts were practiced:
- HTML page structure
- CSS styling
- JavaScript functions
- DOM manipulation
- Event handling
- Arrays and objects
- CRUD operations
- JSON conversion
- Browser localStorage
- Data persistence
- Basic input validation
- Safe rendering of user input
19. Conclusion
The Notes / Todo application successfully demonstrates a frontend-based CRUD application using HTML, CSS, JavaScript, and localStorage.

Users can add, view, edit, delete, and complete notes while the application preserves the data after page refresh. The project also provides a foundation for future expansion into a backend-powered application using REST APIs and a database.
