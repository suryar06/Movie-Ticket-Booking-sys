const seats = document.querySelectorAll('.seat');
const input = document.getElementById('selectedSeats');

seats.forEach(seat => {
    seat.addEventListener('click', () => {
        seat.classList.toggle('selected');
        seat.animate([
            { boxShadow: '0 0 0px #ff0040' },
            { boxShadow: '0 0 20px #ff0040' },
            { boxShadow: '0 0 0px #ff0040' }
        ], { duration: 300 });

        const selected = [...document.querySelectorAll('.seat.selected')].map(s => s.dataset.seat);
        input.value = selected.join(', ');
    });
});
