// Run this once the document is fully loaded
document.addEventListener("DOMContentLoaded", function () {
  const tasks = document.querySelectorAll(".task-item");

  tasks.forEach((task) => {
    task.addEventListener("click", function () {
      // Toggle the 'done' class to change color & appearance via CSS
      this.classList.toggle("done");
    });
  });
});
