/*Profile Dropdown*/
window.toggleMenu = function () {
  const menu = document.getElementById("profileMenu");
  if (menu) menu.classList.toggle("show");
};

/* Close dropdown when clicking outside */
window.addEventListener("click", function (e) {
  const dropdown = document.querySelector(".profile-dropdown");
  const menu = document.getElementById("profileMenu");
  if (dropdown && menu && !dropdown.contains(e.target)) {
    menu.classList.remove("show");
  }
});

/*Task Modal*/
window.openTaskModal = function () {
  const modal = document.getElementById("taskModal");
  if (modal) modal.classList.add("show");
};

window.closeTaskModal = function () {
  const modal = document.getElementById("taskModal");
  if (modal) modal.classList.remove("show");
};

/*HTMX Success Handler*/
document.body.addEventListener("htmx:afterRequest", function (evt) {
  if (evt.detail.elt.id === "taskForm") {
    const form = document.getElementById("taskForm");
    const success = document.getElementById("taskSuccess");
    if (form) form.style.display = "none";
    if (success) success.style.display = "block";
  }
});

// Task action dropdown click handler
document.addEventListener("click", function (e) {
  const trigger = e.target.closest(".action-trigger");
  if (trigger) {
    const id = trigger.getAttribute("data-task-id");
    const menu = document.getElementById("taskMenu-" + id);
    if (!menu) return;
    document.querySelectorAll(".task-dropdown-menu").forEach((m) => {
      if (m !== menu) {
        m.classList.remove("show", "lr");
      }
    });
    const row = trigger.closest("tr");
    const isLastRow = row && row === row.parentElement.lastElementChild;
    menu.classList.toggle("show");
    if (menu.classList.contains("show") && isLastRow) {
      menu.classList.add("lr");
    } else {
      menu.classList.remove("lr");
    }
    return;
  }
  document.querySelectorAll(".task-dropdown-menu").forEach((menu) => {
    menu.classList.remove("show", "lr");
  });
});

// Open View/Edit Task Modal
document.addEventListener("click", function (e) {
  if (e.target.closest(".edit-task-btn")) {
    const btn = e.target.closest(".edit-task-btn");
    const taskId = btn.getAttribute("data-task-id");

    fetch(`/tasks/get/${taskId}`)
      .then((res) => res.json())
      .then((data) => {
        document.getElementById("editTaskId").value = data.id;
        document.getElementById("editTaskTitle").value = data.title;
        document.getElementById("editTaskTitleHidden").value = data.title;
        document.getElementById("editTaskDescription").value = data.description;
        // Set form action
        document
          .getElementById("editTaskForm")
          .setAttribute("hx-post", `/tasks/update/${data.id}`);
        // IMPORTANT: re-process HTMX dynamic form
        htmx.process(document.getElementById("editTaskForm"));

        // Build user checklist
        const userList = document.getElementById("editUserList");
        userList.innerHTML = "";
        data.users.forEach((u) => {
          const checked = data.assigned_ids.includes(u.id) ? "checked" : "";
          userList.innerHTML += `
                      <label class="user-item">
                          <input type="checkbox" name="assigned_users" value="${u.id}" ${checked}>
                          ${u.name}
                      </label>
                  `;
        });
        document.getElementById("editTaskModal").classList.add("show");
        document.getElementById("editTaskForm").style.display = "block";
        document.getElementById("editTaskSuccess").style.display = "none";
      });
  }
});

// Close Edit Modal
window.closeEditTaskModal = function () {
  document.getElementById("editTaskModal").classList.remove("show");
};

// HTMX success for edit
document.body.addEventListener("htmx:afterRequest", function (evt) {
  if (evt.detail.elt.id === "editTaskForm") {
    document.getElementById("editTaskForm").style.display = "none";
    document.getElementById("editTaskSuccess").style.display = "block";
  }
});

// Open Cancel Task Modal
document.addEventListener("click", function (e) {
  if (e.target.closest(".cancel-task-btn")) {
    const btn = e.target.closest(".cancel-task-btn");
    const taskId = btn.getAttribute("data-task-id");

    document.getElementById("cancelTaskId").value = taskId;
    document
      .getElementById("cancelTaskForm")
      .setAttribute("hx-post", `/tasks/cancel/${taskId}`);
    htmx.process(document.getElementById("cancelTaskForm"));

    document.getElementById("cancelTaskModal").classList.add("show");
    document.getElementById("cancelTaskForm").style.display = "block";
    document.getElementById("cancelTaskSuccess").style.display = "none";
  }
});

// Close Cancel Modal
window.closeCancelTaskModal = function () {
  document.getElementById("cancelTaskModal").classList.remove("show");
};

// HTMX success cancel
document.body.addEventListener("htmx:afterRequest", function (evt) {
  if (evt.detail.elt.id === "cancelTaskForm") {
    document.getElementById("cancelTaskForm").style.display = "none";
    document.getElementById("cancelTaskSuccess").style.display = "block";
  }
});
