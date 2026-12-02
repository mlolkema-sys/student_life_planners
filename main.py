from drafter import *
from dataclasses import dataclass
from bakery import assert_equal

hide_debug_information()
set_website_title("Student Life Planner")
set_website_framed(False)
set_site_information(author="Marissa Lolkema",
                     description="Final project submission for a student panning site that is meant to maximize time usage and balance of all activities", 
                     sources="Utilized ChatGPT as shown in Conversations with AI and Conversations with AI Following First Submission", 
                     planning= ["Copy of CSI Final Project 0_Pick a Problem(1)", "Copy of CSI Final Project 1_Design", "Copy of CS1 Final Project 3: Feedback"],
                     links= ["https://mlolkema-sys.github.io/student_life_planners/"], 
                     server=None)

# ---------------------------------------------------------
# WEBSITE APPEARANCE
# ---------------------------------------------------------


set_website_style("sakura")
set_website_title("Student Life Planner")


add_website_css("""
body {
    background: #f3f8f1;
    color: #304238;
    font-family: Arial, sans-serif;
}
h1, h2, h3 {
    color: #355b45;
}
button {
    background-color: #83ad8d !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 10px 17px !important;
    margin: 5px 5px 5px 0 !important;
    font-size: 16px !important;
}
button:hover {
    background-color: #648e70 !important;
}
input, select {
    border: 2px solid #c5d9c5 !important;
    border-radius: 9px !important;
    padding: 9px !important;
    margin: 5px 0 12px 0 !important;
}
.planner-card {
    background: #ffffff;
    border: 1px solid #dce9dc;
    border-radius: 16px;
    padding: 18px;
    margin: 12px 0;
    box-shadow: 0 3px 10px rgba(55, 90, 65, 0.08);
}
.priority-high {
    background: #ffe1df;
    border-left: 8px solid #df6863;
    border-radius: 12px;
    padding: 13px;
    margin: 10px 0;
}
.priority-medium {
    background: #fff2c9;
    border-left: 8px solid #e5b84d;
    border-radius: 12px;
    padding: 13px;
    margin: 10px 0;
}
.priority-low {
    background: #dff1df;
    border-left: 8px solid #70a879;
    border-radius: 12px;
    padding: 13px;
    margin: 10px 0;
}
.day-monday { background: #e7f2e7; }
.day-tuesday { background: #e5f1ed; }
.day-wednesday { background: #edf3df; }
.day-thursday { background: #e2f0e5; }
.day-friday { background: #e9f3e9; }
.day-saturday { background: #e5f0e8; }
.day-sunday { background: #edf4e9; }
.day-card {
    border-radius: 14px;
    padding: 14px;
    margin: 10px 0;
}
.study-timer {
    background: #fff4bd;
    color: #735b16;
    border: 3px solid #efd36c;
    border-radius: 22px;
    padding: 22px;
    text-align: center;
}
.break-timer {
    background: #dff3df;
    color: #356743;
    border: 3px solid #9ac99e;
    border-radius: 22px;
    padding: 22px;
    text-align: center;
}
.timer-number {
    font-size: 58px;
    font-weight: bold;
    text-align: center;
}
.small-note {
    color: #617568;
    font-size: 14px;
}
""")




# ---------------------------------------------------------
# DATA STRUCTURES
# ---------------------------------------------------------


@dataclass
class Task:
    """Stores the information for one academic or personal task.


    Args:
        name (str): The task's name.
        category (str): The task category.
        duration (int): The estimated task duration in minutes.
        deadline_day (str): The weekday when the task is due.
        priority (str): The task's priority level.
        completed (bool): Whether the task has been completed.
        scheduled_day (str): The weekday when the task appears in the schedule.
        scheduled_time (str): A description of the scheduled time.
    """
    name: str
    category: str
    duration: int
    deadline_day: str
    priority: str
    completed: bool
    scheduled_day: str
    scheduled_time: str




@dataclass
class State:
    """Stores information shared throughout the Student Life Planner.


    Args:
        tasks (list[Task]): All tasks entered by the student.
        schedule (list[Task]): Tasks displayed in the weekly schedule.
        selected_day (str): The weekday currently selected.
        study_duration (int): Study timer length in minutes.
        break_duration (int): Break timer length in minutes.
        timer_mode (str): The current timer mode.
    """
    tasks: list[Task]
    schedule: list[Task]
    selected_day: str
    study_duration: int
    break_duration: int
    timer_mode: str




def initial_state() -> State:
    """Creates the starting state for the application.


    Args:
        None


    Returns:
        State: The application state with default settings and empty task lists.
    """
    return State([], [], "Monday", 25, 5, "study")




def test_initial_state():
    """Tests the default application state.


    Args:
        None


    Returns:
        None
    """
    assert_equal(initial_state(), State([], [], "Monday", 25, 5, "study"))
    assert_equal(initial_state().tasks, [])
    assert_equal(initial_state().timer_mode, "study")




test_initial_state()




# ---------------------------------------------------------
# TASK HELPERS
# ---------------------------------------------------------


def calculate_priority(deadline_day: str, selected_day: str) -> str:
    """Suggests a priority based on how soon a deadline occurs.


    Args:
        deadline_day (str): The weekday when the task is due.
        selected_day (str): The weekday used as the starting point.


    Returns:
        str: High, Medium, or Low.
    """
    weekdays = [
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"
    ]


    if deadline_day not in weekdays or selected_day not in weekdays:
        return "Medium"


    days_until_deadline = (
        weekdays.index(deadline_day) - weekdays.index(selected_day)
    ) % 7


    if days_until_deadline <= 1:
        return "High"
    elif days_until_deadline <= 3:
        return "Medium"
    else:
        return "Low"




def test_calculate_priority():
    """Tests priority suggestions for different deadline distances.


    Args:
        None


    Returns:
        None
    """
    assert_equal(calculate_priority("Monday", "Monday"), "High")
    assert_equal(calculate_priority("Wednesday", "Monday"), "Medium")
    assert_equal(calculate_priority("Friday", "Monday"), "Low")




test_calculate_priority()




def rebuild_schedule(state: State) -> None:
    """Refreshes the schedule so it matches the current task list.


    Args:
        state (State): The application state to update.


    Returns:
        None
    """
    state.schedule = []
    for task in state.tasks:
        task.scheduled_day = task.deadline_day
        task.scheduled_time = "Due day"
        state.schedule.append(task)




def test_rebuild_schedule():
    """Tests that all tasks are placed in the schedule by deadline.


    Args:
        None


    Returns:
        None
    """
    state = initial_state()
    first = Task("Read chapter", "Academic", 30, "Tuesday",
                 "High", False, "Not Scheduled", "Not Scheduled")
    second = Task("Call family", "Personal", 15, "Friday",
                  "Low", False, "Not Scheduled", "Not Scheduled")
    state.tasks = [first, second]
    rebuild_schedule(state)
    assert_equal(len(state.schedule), 2)
    assert_equal(state.schedule[0].scheduled_day, "Tuesday")
    assert_equal(state.schedule[1].scheduled_day, "Friday")




test_rebuild_schedule()




def priority_card(task: Task) -> Div:
    """Creates a color-coded display for a task's priority.


    Args:
        task (Task): The task to display.


    Returns:
        Div: A styled task priority display.
    """
    if task.priority == "High":
        style_class = "priority-high"
        emoji = "🔴"
    elif task.priority == "Medium":
        style_class = "priority-medium"
        emoji = "🟡"
    else:
        style_class = "priority-low"
        emoji = "🟢"


    return Div(
        [
            Header(task.name, 3),
            Text(emoji + " " + task.priority + " Priority"),
            Text(task.category + " | " + str(task.duration) + " minutes"),
            Text("Due: " + task.deadline_day)
        ],
        classes=style_class
    )




# ---------------------------------------------------------
# MAIN NAVIGATION
# ---------------------------------------------------------


@route
def index(state: State) -> Page:
    """Opens the home dashboard.


    Args:
        state (State): The current application state.


    Returns:
        Page: The Student Life Planner home page.
    """
    return home(state)




@route
def home(state: State) -> Page:
    """Displays the dashboard and task progress.


    Args:
        state (State): The current application state.


    Returns:
        Page: The home dashboard with navigation buttons.
    """
    completed_count = 0
    for task in state.tasks:
        if task.completed:
            completed_count += 1


    unfinished_count = len(state.tasks) - completed_count


    return Page(state, [
        Header("🌿 Student Life Planner", 1),
        Text("A calmer way to organize school, life, and study time."),
        Div([
            Header("Your Progress", 2),
            Header(str(len(state.tasks)), 1),
            Text("Total Tasks"),
            Text("✅ Completed: " + str(completed_count)),
            Text("📌 Still to do: " + str(unfinished_count))
        ], classes="planner-card"),
        Header("Where would you like to go?", 2),
        Button("📝 My Tasks", "my_tasks"),
        Button("📅 Weekly Schedule", "weekly_schedule"),
        Button("⏱️ Focus Timer", "focus_timer"),
        Button("🌱 Life Planner", "life_planner")
    ])



def test_home():
    """Tests that the home dashboard renders for empty and populated states.

    Args:
        None

    Returns:
        None
    """
    empty_state = initial_state()
    assert_equal(type(home(empty_state)), Page)

    populated_state = initial_state()
    populated_state.tasks.append(
        Task("Read chapter", "Academic", 30, "Tuesday",
             "High", True, "Tuesday", "Due day")
    )
    assert_equal(type(home(populated_state)), Page)


test_home()



def test_index():
    """Tests that the main route opens the home page.

    Args:
        None

    Returns:
        None
    """
    state = initial_state()
    assert_equal(type(index(state)), Page)
    assert_equal(type(index(initial_state())), Page)


test_index()







# ---------------------------------------------------------
# TASK LIST, ADDING, EDITING, AND DELETING
# ---------------------------------------------------------


@route
def my_tasks(state: State) -> Page:
    """Displays tasks with options to complete, edit, or delete them.


    Args:
        state (State): The current application state.


    Returns:
        Page: The task list and task management buttons.
    """
    page_content = [
        Header("📝 My Tasks", 1),
        Text("Keep track of assignments and personal responsibilities."),
        Button("➕ Add a New Task", "new_task")
    ]


    if len(state.tasks) == 0:
        page_content.append(
            Div([Text("You have not added any tasks yet. 🌱")],
                classes="planner-card")
        )


    for index, task in enumerate(state.tasks):
        if task.completed:
            status = "✅ Completed"
        else:
            status = "📌 Not completed"


        priority_buttons = []
        for level, icon in [("High", "🔴"), ("Medium", "🟡"), ("Low", "🟢")]:
            if task.priority != level:
                priority_buttons.append(
                    Button(
                        icon + " Set " + level,
                        "set_priority",
                        [
                            Argument("task_index", index),
                            Argument("new_priority", level)
                        ]
                    )
                )


        page_content.append(
            Div([
                Header(task.name, 2),
                Text("Category: " + task.category),
                Text("Duration: " + str(task.duration) + " minutes"),
                Text("Deadline: " + task.deadline_day),
                Text("Status: " + status),
                priority_card(task),
                Text("Quick Change Priority:"),
                *priority_buttons,
                Button("✏️ Edit Task", "edit_task_form",
                       [Argument("task_index", index)]),
                Button("✅ Mark Complete", "complete_task",
                       [Argument("task_index", index)]),
                Button("🗑️ Delete Task", "delete_task",
                       [Argument("task_index", index)])
            ], classes="planner-card")
        )



    page_content.append(Button("🏡 Home", "home"))
    return Page(state, page_content)



def test_my_tasks():
    """Tests the task list page with empty and populated task lists.

    Args:
        None

    Returns:
        None
    """
    empty_state = initial_state()
    assert_equal(type(my_tasks(empty_state)), Page)

    populated_state = initial_state()
    populated_state.tasks.append(
        Task("Lab Report", "Academic", 60, "Thursday",
             "High", False, "Thursday", "Due day")
    )
    assert_equal(type(my_tasks(populated_state)), Page)


test_my_tasks()







@route
def set_priority(state: State, task_index: int, new_priority: str) -> Page:
    """Updates the priority level of a single task.


    Args:
        state (State): The current application state.
        task_index (int): The position of the task in the list.
        new_priority (str): High, Medium, or Low.


    Returns:
        Page: The updated task list.
    """
    valid_priorities = ["High", "Medium", "Low"]
    if 0 <= task_index < len(state.tasks) and new_priority in valid_priorities:
        state.tasks[task_index].priority = new_priority
    return my_tasks(state)




def test_set_priority():
    """Tests directly updating a task's priority level.


    Args:
        None


    Returns:
        None
    """
    state_one = initial_state()
    state_one.tasks.append(
        Task("Lab Report", "Academic", 60, "Thursday",
             "Low", False, "Thursday", "Due day")
    )
    set_priority(state_one, 0, "High")
    assert_equal(state_one.tasks[0].priority, "High")


    # Invalid priority string should not overwrite existing priority
    set_priority(state_one, 0, "Urgent")
    assert_equal(state_one.tasks[0].priority, "High")


    # Out-of-bounds index should do nothing
    set_priority(state_one, 5, "Low")
    assert_equal(state_one.tasks[0].priority, "High")


test_set_priority()



@route
def new_task(state: State) -> Page:
    """Displays the form for creating a task.


    Args:
        state (State): The current application state.


    Returns:
        Page: A form for entering task information.
    """
    return Page(state, [
        Header("➕ Add a New Task", 1),
        Text("Task Name:"),
        TextBox("task_name"),
        Text("Estimated Duration in Minutes:"),
        TextBox("duration", 30, "number"),
        Text("Task Category:"),
        SelectBox("category", ["Academic", "Personal"], "Academic"),
        Text("Deadline Day:"),
        SelectBox(
            "deadline_day",
            ["Monday", "Tuesday", "Wednesday", "Thursday",
             "Friday", "Saturday", "Sunday"],
            state.selected_day
        ),
        Text("Priority Level:"),
        SelectBox(
            "priority_choice",
            ["Auto (Based on Deadline)", "High", "Medium", "Low"],
            "Auto (Based on Deadline)"
        ),
        CheckBox("is_completed", False),
        Text("Check this box if the task is already completed."),
        Button("Save Task", "add_task"),
        Button("Cancel", "my_tasks")
    ])



def test_new_task():
    """Tests that the new-task form renders with the selected day.

    Args:
        None

    Returns:
        None
    """
    state = initial_state()
    assert_equal(type(new_task(state)), Page)

    state.selected_day = "Friday"
    assert_equal(type(new_task(state)), Page)


test_new_task()







@route
def add_task(state: State, task_name: str, duration: int,
             category: str, deadline_day: str,
             priority_choice: str, is_completed: bool) -> Page:
    """Validates and adds a task to the application.


    Args:
        state (State): The current application state.
        task_name (str): The task name entered by the user.
        duration (int): The estimated task duration.
        category (str): Academic or Personal.
        deadline_day (str): The task's deadline weekday.
        priority_choice (str): Manual priority or Auto.
        is_completed (bool): Whether the task is already complete.


    Returns:
        Page: The updated task list or an error message.
    """
    if task_name.strip() == "" or duration <= 0:
        return Page(state, [
            Header("Invalid Task"),
            Text("Enter a task name and a duration greater than zero."),
            Button("Return to Tasks", "my_tasks")
        ])


    if priority_choice == "Auto (Based on Deadline)":
        priority = calculate_priority(deadline_day, state.selected_day)
    else:
        priority = priority_choice


    new_task_item = Task(
        task_name.strip(), category, duration, deadline_day,
        priority, is_completed, deadline_day, "Due day"
    )
    state.tasks.append(new_task_item)
    rebuild_schedule(state)
    return my_tasks(state)




def test_add_task():
    """Tests adding valid tasks with auto and manual priorities.


    Args:
        None


    Returns:
        None
    """
    state_one = initial_state()
    add_task(state_one, "Biology Exam", 90, "Academic", "Monday",
             "Auto (Based on Deadline)", False)
    assert_equal(len(state_one.tasks), 1)
    assert_equal(state_one.tasks[0].priority, "High")


    state_two = initial_state()
    add_task(state_two, "Club Meeting", 45, "Personal", "Monday",
             "Low", False)
    assert_equal(state_two.tasks[0].priority, "Low")


    state_three = initial_state()
    add_task(state_three, "   ", 30, "Personal", "Tuesday", "Medium", False)
    assert_equal(len(state_three.tasks), 0)




test_add_task()



@route
def edit_task_form(state: State, task_index: int) -> Page:
    """Displays an editable form for the selected task.


    Args:
        state (State): The current application state.
        task_index (int): The position of the task to edit.


    Returns:
        Page: A form pre-filled with the selected task's information.
    """
    if task_index < 0 or task_index >= len(state.tasks):
        return Page(state, [
            Header("Task Not Found"),
            Button("Return to Tasks", "my_tasks")
        ])


    task = state.tasks[task_index]
    return Page(state, [
        Header("✏️ Edit Task", 1),
        Text("Task Name:"),
        TextBox("task_name", task.name),
        Text("Estimated Duration in Minutes:"),
        TextBox("duration", task.duration, "number"),
        Text("Task Category:"),
        SelectBox("category", ["Academic", "Personal"], task.category),
        Text("Deadline Day:"),
        SelectBox(
            "deadline_day",
            ["Monday", "Tuesday", "Wednesday", "Thursday",
             "Friday", "Saturday", "Sunday"],
            task.deadline_day
        ),
        Header("Change Priority", 2),
        Text("Choose the priority that best reflects how important this task is."),
        SelectBox("priority", ["High", "Medium", "Low"], task.priority),
        CheckBox("is_completed", task.completed),
        Text("Check this box if the task is completed."),
        Button("Save Changes", "save_task_edit",
               [Argument("task_index", task_index)]),
        Button("Cancel", "my_tasks")
    ])



def test_edit_task_form():
    """Tests the edit form for valid and invalid task positions.

    Args:
        None

    Returns:
        None
    """
    state = initial_state()
    state.tasks.append(
        Task("Essay", "Academic", 30, "Tuesday", "Medium",
             False, "Tuesday", "Due day")
    )
    assert_equal(type(edit_task_form(state, 0)), Page)
    assert_equal(type(edit_task_form(state, 5)), Page)


test_edit_task_form()







@route
def save_task_edit(state: State, task_index: int, task_name: str,
                   duration: int, category: str, deadline_day: str,
                   priority: str, is_completed: bool) -> Page:
    """Saves edited task details, including the manually selected priority.


    Args:
        state (State): The current application state.
        task_index (int): The position of the task being edited.
        task_name (str): The updated task name.
        duration (int): The updated duration in minutes.
        category (str): The updated task category.
        deadline_day (str): The updated deadline weekday.
        priority (str): The user's selected priority.
        is_completed (bool): The updated completion status.


    Returns:
        Page: The updated task list or an error message.
    """
    if task_index < 0 or task_index >= len(state.tasks):
        return my_tasks(state)


    if task_name.strip() == "" or duration <= 0:
        return Page(state, [
            Header("Invalid Changes"),
            Text("Enter a task name and a duration greater than zero."),
            Button("Return to Tasks", "my_tasks")
        ])


    task = state.tasks[task_index]
    task.name = task_name.strip()
    task.duration = duration
    task.category = category
    task.deadline_day = deadline_day
    task.priority = priority
    task.completed = is_completed
    task.scheduled_day = deadline_day
    task.scheduled_time = "Due day"


    rebuild_schedule(state)
    return my_tasks(state)




def test_save_task_edit():
    """Tests editing task details and manually changing priority.


    Args:
        None


    Returns:
        None
    """
    state_one = initial_state()
    state_one.tasks.append(
        Task("Essay", "Academic", 30, "Tuesday", "Low",
             False, "Tuesday", "Due day")
    )
    save_task_edit(state_one, 0, "Final Essay", 60, "Academic",
                   "Friday", "High", False)
    assert_equal(state_one.tasks[0].name, "Final Essay")
    assert_equal(state_one.tasks[0].priority, "High")
    assert_equal(state_one.tasks[0].deadline_day, "Friday")


    state_two = initial_state()
    state_two.tasks.append(
        Task("Reading", "Academic", 20, "Wednesday", "Medium",
             False, "Wednesday", "Due day")
    )
    save_task_edit(state_two, 0, "Reading", 20, "Personal",
                   "Thursday", "Low", True)
    assert_equal(state_two.tasks[0].category, "Personal")
    assert_equal(state_two.tasks[0].priority, "Low")
    assert_equal(state_two.tasks[0].completed, True)


    state_three = initial_state()
    save_task_edit(state_three, 4, "Missing", 20, "Academic",
                   "Monday", "High", False)
    assert_equal(state_three.tasks, [])




test_save_task_edit()




@route
def complete_task(state: State, task_index: int) -> Page:
    """Marks the selected task as completed.


    Args:
        state (State): The current application state.
        task_index (int): The task's position in the task list.


    Returns:
        Page: The updated task list.
    """
    if 0 <= task_index < len(state.tasks):
        state.tasks[task_index].completed = True
    return my_tasks(state)




def test_complete_task():
    """Tests completing a task and handling invalid positions.


    Args:
        None


    Returns:
        None
    """
    state_one = initial_state()
    state_one.tasks.append(
        Task("History Essay", "Academic", 60, "Wednesday",
             "Medium", False, "Wednesday", "Due day")
    )
    complete_task(state_one, 0)
    assert_equal(state_one.tasks[0].completed, True)


    state_two = initial_state()
    state_two.tasks.append(
        Task("Study", "Personal", 30, "Friday",
             "Low", False, "Friday", "Due day")
    )
    complete_task(state_two, 2)
    assert_equal(state_two.tasks[0].completed, False)


    state_three = initial_state()
    complete_task(state_three, 0)
    assert_equal(state_three.tasks, [])




test_complete_task()




@route
def delete_task(state: State, task_index: int) -> Page:
    """Deletes a task and refreshes the weekly schedule.


    Args:
        state (State): The current application state.
        task_index (int): The position of the task to delete.


    Returns:
        Page: The updated task list.
    """
    if 0 <= task_index < len(state.tasks):
        del state.tasks[task_index]
        rebuild_schedule(state)
    return my_tasks(state)




def test_delete_task():
    """Tests deleting tasks and handling invalid positions.


    Args:
        None


    Returns:
        None
    """
    state_one = initial_state()
    state_one.tasks.append(
        Task("Laundry", "Personal", 30, "Friday", "Low",
             False, "Friday", "Due day")
    )
    rebuild_schedule(state_one)
    delete_task(state_one, 0)
    assert_equal(len(state_one.tasks), 0)
    assert_equal(len(state_one.schedule), 0)


    state_two = initial_state()
    state_two.tasks.append(
        Task("Study", "Academic", 45, "Tuesday", "High",
             False, "Tuesday", "Due day")
    )
    rebuild_schedule(state_two)
    delete_task(state_two, 5)
    assert_equal(len(state_two.tasks), 1)
    assert_equal(len(state_two.schedule), 1)


    state_three = initial_state()
    delete_task(state_three, 0)
    assert_equal(state_three.tasks, [])




test_delete_task()




# ---------------------------------------------------------
# WEEKLY SCHEDULE
# ---------------------------------------------------------


@route
def weekly_schedule(state: State) -> Page:
    """Displays all tasks grouped under their scheduled weekday.


    Args:
        state (State): The current application state.


    Returns:
        Page: The selected day's schedule.
    """
    page_content = [
        Header("📅 Weekly Schedule", 1),
        Header("Selected Day: " + state.selected_day, 2),
        Text("Tasks are placed on the day they are due."),
        Button("Change Selected Day", "select_day_form")
    ]


    found_task = False
    for task in state.schedule:
        if task.scheduled_day == state.selected_day:
            found_task = True
            if task.completed:
                status = "✅ Completed"
            else:
                status = "📌 Needs to be done"


            page_content.append(
                Div([
                    Header(task.name, 3),
                    Text(task.category + " | " +
                         str(task.duration) + " minutes"),
                    Text("Priority: " + task.priority),
                    Text(status)
                ], classes="planner-card")
            )


    if not found_task:
        page_content.append(
            Div([Text("A clear day! Nothing is scheduled here. 🌿")],
                classes="planner-card")
        )


    page_content.extend([
        Button("View All Tasks", "my_tasks"),
        Button("🏡 Home", "home")
    ])
    return Page(state, page_content)



def test_weekly_schedule():
    """Tests the weekly schedule with and without a task on the selected day.

    Args:
        None

    Returns:
        None
    """
    empty_state = initial_state()
    assert_equal(type(weekly_schedule(empty_state)), Page)

    scheduled_state = initial_state()
    scheduled_state.schedule.append(
        Task("Physics Homework", "Academic", 45, "Monday", "High",
             False, "Monday", "Due day")
    )
    assert_equal(type(weekly_schedule(scheduled_state)), Page)


test_weekly_schedule()







@route
def select_day_form(state: State) -> Page:
    """Displays the form for selecting a weekday.


    Args:
        state (State): The current application state.


    Returns:
        Page: A weekday selection form.
    """
    return Page(state, [
        Header("Choose a Day", 1),
        SelectBox(
            "new_day",
            ["Monday", "Tuesday", "Wednesday", "Thursday",
             "Friday", "Saturday", "Sunday"],
            state.selected_day
        ),
        Button("Save Selected Day", "select_day"),
        Button("Cancel", "weekly_schedule")
    ])



def test_select_day_form():
    """Tests that the weekday selection form renders for different days.

    Args:
        None

    Returns:
        None
    """
    state = initial_state()
    assert_equal(type(select_day_form(state)), Page)

    state.selected_day = "Sunday"
    assert_equal(type(select_day_form(state)), Page)


test_select_day_form()







@route
def select_day(state: State, new_day: str) -> Page:
    """Updates the selected weekday.


    Args:
        state (State): The current application state.
        new_day (str): The weekday selected by the student.


    Returns:
        Page: The schedule for the newly selected weekday.
    """
    state.selected_day = new_day
    return weekly_schedule(state)




def test_select_day():
    """Tests changing the selected weekday.


    Args:
        None


    Returns:
        None
    """
    state_one = initial_state()
    select_day(state_one, "Friday")
    assert_equal(state_one.selected_day, "Friday")


    state_two = initial_state()
    select_day(state_two, "Wednesday")
    assert_equal(state_two.selected_day, "Wednesday")


    state_three = initial_state()
    select_day(state_three, "Sunday")
    assert_equal(state_three.selected_day, "Sunday")




test_select_day()




# ---------------------------------------------------------
# FOCUS TIMER
# ---------------------------------------------------------


@route
def focus_timer(state: State) -> Page:
    """Displays a large study or break countdown timer.


    Args:
        state (State): The current application state.


    Returns:
        Page: The timer page with the current countdown.
    """
    if state.timer_mode == "study":
        current_duration = state.study_duration
        mode_title = "📚 Study Time"
        timer_class = "study-timer"
        mode_message = "Stay focused. You are making progress!"
    else:
        current_duration = state.break_duration
        mode_title = "🌿 Break Time"
        timer_class = "break-timer"
        mode_message = "Relax, recharge, and take a breath."


    return Page(state, [
        Header("⏱️ Focus Timer", 1),
        Div([
            Header(mode_title, 2),
            Text("Session length: " + str(current_duration) + " minutes"),
            Text(mode_message),
            Timer(
                current_duration * 60 * 1000,
                "timer_finished",
                controls=True,
                style_font_size="58px",
                style_padding="20px",
                style_border_radius="20px"
            )
        ], classes=timer_class),
        Text("Study Duration: " + str(state.study_duration) + " minutes"),
        Text("Break Duration: " + str(state.break_duration) + " minutes"),
        Button("Switch Study / Break", "change_timer_mode"),
        Button("Change Timer Settings", "timer_settings"),
        Button("🏡 Home", "home")
    ])



def test_focus_timer():
    """Tests the timer page in study and break modes.

    Args:
        None

    Returns:
        None
    """
    state = initial_state()
    assert_equal(type(focus_timer(state)), Page)

    state.timer_mode = "break"
    assert_equal(type(focus_timer(state)), Page)


test_focus_timer()







@route
def timer_finished(state: State) -> Page:
    """Switches to the other timer mode when a countdown finishes.


    Args:
        state (State): The current application state.


    Returns:
        Page: The timer page with the next mode.
    """
    if state.timer_mode == "study":
        state.timer_mode = "break"
    else:
        state.timer_mode = "study"
    return focus_timer(state)




def test_timer_finished():
    """Tests automatic switching between study and break modes.


    Args:
        None


    Returns:
        None
    """
    state_one = initial_state()
    timer_finished(state_one)
    assert_equal(state_one.timer_mode, "break")


    state_two = initial_state()
    state_two.timer_mode = "break"
    timer_finished(state_two)
    assert_equal(state_two.timer_mode, "study")


    state_three = initial_state()
    state_three.timer_mode = "study"
    timer_finished(state_three)
    assert_equal(state_three.timer_mode, "break")




test_timer_finished()




@route
def timer_settings(state: State) -> Page:
    """Displays inputs for changing timer durations.


    Args:
        state (State): The current application state.


    Returns:
        Page: A form for setting study and break lengths.
    """
    return Page(state, [
        Header("⚙️ Timer Settings", 1),
        Text("Study Duration in Minutes:"),
        TextBox("new_study_duration", state.study_duration, "number"),
        Text("Break Duration in Minutes:"),
        TextBox("new_break_duration", state.break_duration, "number"),
        Button("Save Timer Settings", "save_timer_settings"),
        Button("Cancel", "focus_timer")
    ])



def test_timer_settings():
    """Tests that timer settings render with default and changed durations.

    Args:
        None

    Returns:
        None
    """
    state = initial_state()
    assert_equal(type(timer_settings(state)), Page)

    state.study_duration = 40
    state.break_duration = 8
    assert_equal(type(timer_settings(state)), Page)


test_timer_settings()







@route
def save_timer_settings(state: State, new_study_duration: int,
                        new_break_duration: int) -> Page:
    """Updates timer lengths after checking that both are positive.


    Args:
        state (State): The current application state.
        new_study_duration (int): The new study length in minutes.
        new_break_duration (int): The new break length in minutes.


    Returns:
        Page: The timer page with the saved settings.
    """
    if new_study_duration > 0 and new_break_duration > 0:
        state.study_duration = new_study_duration
        state.break_duration = new_break_duration
    return focus_timer(state)




def test_save_timer_settings():
    """Tests valid and invalid timer settings.


    Args:
        None


    Returns:
        None
    """
    state_one = initial_state()
    save_timer_settings(state_one, 30, 10)
    assert_equal(state_one.study_duration, 30)
    assert_equal(state_one.break_duration, 10)


    state_two = initial_state()
    save_timer_settings(state_two, 0, 10)
    assert_equal(state_two.study_duration, 25)
    assert_equal(state_two.break_duration, 5)


    state_three = initial_state()
    save_timer_settings(state_three, 45, -5)
    assert_equal(state_three.study_duration, 25)
    assert_equal(state_three.break_duration, 5)




test_save_timer_settings()




@route
def change_timer_mode(state: State) -> Page:
    """Switches the timer between study and break modes.


    Args:
        state (State): The current application state.


    Returns:
        Page: The timer page in the newly selected mode.
    """
    if state.timer_mode == "study":
        state.timer_mode = "break"
    else:
        state.timer_mode = "study"
    return focus_timer(state)




def test_change_timer_mode():
    """Tests switching timer modes in both directions.


    Args:
        None


    Returns:
        None
    """
    state_one = initial_state()
    change_timer_mode(state_one)
    assert_equal(state_one.timer_mode, "break")


    state_two = initial_state()
    state_two.timer_mode = "break"
    change_timer_mode(state_two)
    assert_equal(state_two.timer_mode, "study")


    state_three = initial_state()
    state_three.timer_mode = "other"
    change_timer_mode(state_three)
    assert_equal(state_three.timer_mode, "study")




test_change_timer_mode()




# ---------------------------------------------------------
# LIFE PLANNER
# ---------------------------------------------------------


@route
def life_planner(state: State) -> Page:
    """Displays unfinished tasks grouped by their deadline weekday.


    Args:
        state (State): The current application state.


    Returns:
        Page: A color-coded weekly list of unfinished tasks.
    """
    weekdays = [
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"
    ]
    day_classes = [
        "day-monday", "day-tuesday", "day-wednesday",
        "day-thursday", "day-friday", "day-saturday",
        "day-sunday"
    ]


    page_content = [
        Header("🌱 Life Planner", 1),
        Text("Your unfinished responsibilities, organized by day.")
    ]


    for day_index, day in enumerate(weekdays):
        day_content = [Header(day, 2)]
        found_task = False


        for task in state.tasks:
            if task.deadline_day == day and not task.completed:
                found_task = True
                day_content.append(
                    Div([
                        Header(task.name, 3),
                        Text(task.category + " | " +
                             str(task.duration) + " minutes"),
                        Text("Priority: " + task.priority)
                    ], classes="planner-card")
                )


        if not found_task:
            day_content.append(Text("Nothing due this day. 🌼"))


        page_content.append(
            Div(day_content, classes="day-card " + day_classes[day_index])
        )


    page_content.extend([
        Button("📝 My Tasks", "my_tasks"),
        Button("🏡 Home", "home")
    ])
    return Page(state, page_content)



def test_life_planner():
    """Tests the life planner with no tasks and with unfinished tasks.

    Args:
        None

    Returns:
        None
    """
    empty_state = initial_state()
    assert_equal(type(life_planner(empty_state)), Page)

    populated_state = initial_state()
    populated_state.tasks.append(
        Task("Study for exam", "Academic", 90, "Wednesday",
             "High", False, "Wednesday", "Due day")
    )
    assert_equal(type(life_planner(populated_state)), Page)


test_life_planner()







# ---------------------------------------------------------
# START APPLICATION
# ---------------------------------------------------------


start_server(initial_state())



