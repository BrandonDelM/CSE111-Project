const selectElement = document.getElementById('argument-select');

function disable_visible() {
    document.querySelector('.argument-1').style.visibility = 'hidden';
    document.querySelector('.argument-2').style.visibility = 'hidden';
    document.querySelector('.argument-3').style.visibility = 'hidden';
    document.querySelector('.argument-4').style.visibility = 'hidden';
    document.querySelector('.argument-5').style.visibility = 'hidden';
    document.querySelector('.argument-6').style.visibility = 'hidden';
    document.querySelector('.argument-7').style.visibility = 'hidden';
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
    } else if (selectedValue === 'put-event') {
        i = 5
    } else if (selectedValue === 'get-events') {
        i = 6
    } else if (selectedValue === 'get-clubs') {
        i = 7
    }

    disable_visible();
    document.querySelector(`.argument-${i}`).style.visibility = 'visible';
});

const button = document.getElementById("submit-button");
button.addEventListener("click", function() {
  alert("Test!");
});