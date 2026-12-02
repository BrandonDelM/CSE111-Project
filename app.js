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
    document.querySelector(`.argument-${i}`).style.display = 'block';
});

const buttons = document.querySelectorAll(".submit-button");
for (button of buttons) {
    button.addEventListener("click", function(event) {
        const activePanel = event.target.closest('[class^="argument-"]');
        const selectedValue = activePanel.className
        if (selectedValue === 'argument-1') {
            
        } else if (selectedValue === 'argument-2') {

        } else if (selectedValue === 'argument-3') {
            
        } else if (selectedValue === 'argument-4') {
            
        } else if (selectedValue === 'argument-5') {
            
        } else if (selectedValue === 'argument-6') {
            
        } else if (selectedValue === 'argument-7') {
            
        }
    });
}