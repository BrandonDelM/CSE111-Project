import { createEvents, createClub, addMembers, addOfficer, processEvent, searchClubs, searchEvents, getCategories } from "./api.js";
const selectElement = document.getElementById('argument-select');

function disable_visible() {
    document.querySelector('.argument-1').style.display = 'none';
    document.querySelector('.argument-2').style.display = 'none';
    document.querySelector('.argument-3').style.display = 'none';
    document.querySelector('.argument-4').style.display = 'none';
    document.querySelector('.argument-5').style.display = 'none';
    document.querySelector('.argument-6').style.display = 'none';
    document.querySelector('.argument-7').style.display = 'none';
}

// Column order for every event table
const EVENT_COLUMNS = ['event_name', 'club_name', 'date', 'start', 'end', 'location'];

function populate_table(data, columnOrder) {
    const container = document.querySelector('.data-table');
    container.replaceChildren();

    if (!Array.isArray(data) || data.length === 0) {
        container.textContent = 'No results found.';
        return;
    }

    const table = document.createElement('table');
    const headerRow = document.createElement('tr');
    const columns = columnOrder ?? Object.keys(data[0]);

    for (const column of columns) {
        const header = document.createElement('th');
        header.textContent = column.replaceAll('_', ' ');
        headerRow.appendChild(header);
    }
    table.appendChild(headerRow);

    for (const row of data) {
        const tableRow = document.createElement('tr');
        for (const column of columns) {
            const cell = document.createElement('td');
            cell.textContent = row[column] ?? '';
            tableRow.appendChild(cell);
        }
        table.appendChild(tableRow);
    }

    container.appendChild(table);
}

// Build one checkbox per club category for the Search Clubs form
async function load_categories() {
    const container = document.querySelector('#get-clubs-categories');
    try {
        const categories = await getCategories();
        for (const category of categories) {
            const label = document.createElement('label');
            const checkbox = document.createElement('input');
            checkbox.type = 'checkbox';
            checkbox.value = category;
            label.appendChild(checkbox);
            label.appendChild(document.createTextNode(category));
            container.appendChild(label);
        }
    } catch (err) {
        container.textContent = 'Could not load categories: ' + err.message;
    }
}
load_categories();

selectElement.addEventListener('change', (event) => {
    const selectedValue = event.target.value;
    let i = 0;
    if (selectedValue === 'post-events') {
        i = 1
    } else if (selectedValue === 'post-members') {
        i = 2
    } else if (selectedValue === 'put-officers') {
        i = 3
    } else if (selectedValue === 'post-club') {
        i = 4
    } else if (selectedValue === 'get-event-info') {
        i = 5
    } else if (selectedValue === 'get-events') {
        i = 6
    } else if (selectedValue === 'get-clubs') {
        i = 7
    }

    disable_visible();
    document.querySelector('.data-table').replaceChildren();
    //clears checkboxes
    document.querySelectorAll('input[type="text"]').forEach((box) => box.value = '');
    document.querySelectorAll('input[type="checkbox"]').forEach((box) => box.checked = false);
    //clears date
    document.querySelectorAll('input[type="date"]').forEach((box) => box.value = '');
    document.querySelector(`.argument-${i}`).style.display = 'block';
});

const buttons = document.querySelectorAll(".submit-button");
for (const button of buttons) {
    button.addEventListener("click", async function(event) {
        try {
            const activePanel = event.target.closest('[class^="argument-"]');
            const selectedValue = activePanel.className
            if (selectedValue === 'argument-1') {
                const event_name = document.querySelector('#post-events-arg1').value
                const club = document.querySelector('#post-events-arg2').value
                const location = document.querySelector('#post-events-arg3').value
                const date = document.querySelector('#post-events-arg4').value
                const start = document.querySelector('#post-events-arg5').value
                const end = document.querySelector('#post-events-arg6').value
                if (event_name && club && location && date && start && end) {
                    const data = await createEvents(event_name, club, location, date, start, end)
                    populate_table(data, EVENT_COLUMNS)
                }
            } else if (selectedValue === 'argument-2') {
                const id = document.querySelector('#post-members-arg1').value
                const club = document.querySelector('#post-members-arg2').value
                if (id && club) {
                    const data = await addMembers(id, club)
                    populate_table(data)
                }
            } else if (selectedValue === 'argument-3') {
                const id = document.querySelector('#put-officers-arg1').value
                const position = document.querySelector('#put-officers-arg2').value
                const club = document.querySelector('#put-officers-arg3').value
                if (id && club && position) {
                    const data = await addOfficer(id, position, club)
                    populate_table(data)
                }
            } else if (selectedValue === 'argument-4') {
                const club = document.querySelector('#post-club-arg1').value
                const category = document.querySelector('#post-club-arg2').value
                const description = document.querySelector('#post-club-arg3').value
                if (club && category && description) {
                    const data = await createClub(club, category, description)
                    populate_table(data)
                }
            } else if (selectedValue === 'argument-5') {
                const event = document.querySelector('#get-event-info-arg1').value
                const club = document.querySelector('#get-event-info-arg2').value
                if (event && club) {
                    const data = await processEvent(event, club)
                    populate_table(data,EVENT_COLUMNS)
                }
            } else if (selectedValue === 'argument-6') {
                const event = document.querySelector('#get-events-arg1').value
                const club = document.querySelector('#get-events-arg2').value
                const date = document.querySelector('#get-events-arg3').value
                if (event || club || date) {
                    const data = await searchEvents(event, club, date)
                    populate_table(data,EVENT_COLUMNS)
                }
            } else if (selectedValue === 'argument-7') {
                const club = document.querySelector('#get-clubs-arg1').value
                const categories = Array.from(
                    document.querySelectorAll('#get-clubs-categories input:checked'),
                    (checkbox) => checkbox.value
                )
                if (club || categories.length > 0) {
                    const data = await searchClubs(club, categories)
                    populate_table(data)
                }
            }
        } catch (err) {
            // Show errors on the page instead of failing silently
            document.querySelector('.data-table').textContent = 'Error: ' + err.message;
        }
    });
}
