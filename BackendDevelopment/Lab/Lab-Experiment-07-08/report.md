# Experiment 07 & 08: ES6, DOM Manipulation, and Event Handling

## 1. Aim
Implement an interactive task list with JavaScript and the browser DOM.

## 2. Objective
Practice event-driven updates by adding, completing, and deleting tasks.

## 3. Problem Statement
Maintain a temporary task list that updates without reloading the page.

## 4. Theory / Concepts
The implementation uses a `Task` class, arrow functions, destructuring, spread syntax, DOM nodes, click and keyboard listeners, and event delegation.

## 5. Technologies and Tools Used
Modern JavaScript, HTML, embedded CSS, and a modern browser.

## 6. System / Project Structure
`index.html` defines controls and loads `app.js`; `app.js` implements task state and behavior.

## 7. Implementation
The script creates task objects, renders list elements, adds tasks on button/Enter, toggles completion on task clicks, and removes tasks through a delegated list listener.

## 8. Important Code Explanation
`renderTasks` rebuilds the list from the array. The delegated listener identifies the parent item using `data-id`, then maps state to toggle or filters it to delete.

## 9. Execution / Testing
Open the page and manually add, toggle, and delete a task. No automated suite exists and no live browser test was run for this documentation update.

## 10. Output / Results
Tasks display in a list; completed tasks get the `done` style. Reloading resets state.

## 11. Observations
This implementation is a subset of the broader subjects listed in its original README. There is no persistence.

## 12. Challenges and Solutions
No code was changed; documentation is scoped to the implementation observed.

## 13. Learning Outcomes
The app demonstrates event-driven rendering and event delegation.

## 14. Conclusion
The experiment is a client-side interactive to-do list, not a backend application.
