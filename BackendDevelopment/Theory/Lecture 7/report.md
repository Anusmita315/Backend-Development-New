# Lecture 7: JSON and Browser Storage

## Objective

Represent structured data with JSON, persist it in browser storage, and apply these patterns in a small notes application.

## Technologies Used

- HTML
- CSS
- JavaScript
- JSON
- Browser localStorage and sessionStorage

## Project Structure

~~~text
Lecture 7/
├── Exercise HTML files for storage and JSON
├── Exercise HTML files for helper and DevTools patterns
├── Final-Task-Notes-App.html
└── Existing exercise screenshots
~~~

## Implementation

The exercises demonstrate localStorage, sessionStorage, JSON.stringify, JSON.parse, JSON objects, and helper functions for saving and loading data. The notes app stores notes in localStorage and supports adding, editing, deleting, and completing notes. It records creation and update timestamps and escapes note text before inserting it into the rendered page.

## Important Code

~~~javascript
function saveNotes(notes) {
    localStorage.setItem("notes", JSON.stringify(notes));
}

function escapeHTML(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}
~~~

## Testing and Verification

No automated test suite was found. The HTML exercises can be opened in a browser. Before/after storage screenshots and notes-app evidence are present in the folder; no separate execution log is available.

## Screenshots / Evidence

Existing evidence includes Exercise-2.1-localStorage.png, Exercise-2.2-sessionStorage.png, Exercise-2.3-JSON-stringify.png, Exercise-2.4-JSON-parse.png, Exercise-3.1-SessionStorage-Before.png, Exercise-3.1-SessionStorage-After.png, Exercise-6.1-Complete-JSON-Flow.png, Exercise-7.2-Helper-Pattern.png, Exercise-8.1-DevTools.png, and Final-Task-Notes-App-Delete.png.

## Key Learning Outcomes

- Serialize and parse JSON data.
- Compare persistent localStorage with tab/session-scoped sessionStorage.
- Keep storage operations reusable with helper functions.
- Build a browser-side CRUD notes flow.
- Escape text before rendering it as HTML.

## Conclusion

The lecture progresses from JSON and browser storage fundamentals to a localStorage-backed notes application with basic editing and safe text rendering.
