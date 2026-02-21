function nextStep(step) {
    document.querySelectorAll('.step').forEach(s => s.classList.remove('active'));
    document.querySelector(`.step[data-step="${step}"]`).classList.add('active');
}

document.getElementById('eventForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const errEl = document.getElementById('error');
    errEl.style.display = 'none';

    // Step 1: Create event
    const eventRes = await fetch('/api/events/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            event_website: document.getElementById('event_website').value,
            event_start_time: document.getElementById('event_start_time').value,
            booking_start_time: document.getElementById('booking_start_time').value,
        }),
    });

    if (!eventRes.ok) {
        const data = await eventRes.json();
        errEl.textContent = data.detail || 'Failed to create event';
        errEl.style.display = 'block';
        return;
    }
    const event = await eventRes.json();

    // Step 2: Create bookings
    const bookingRes = await fetch('/api/bookings/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            event_id: event.event_id,
            start_date: document.getElementById('start_date').value,
            end_date: document.getElementById('end_date').value,
            booking_mode: document.getElementById('booking_mode').value,
        }),
    });

    if (!bookingRes.ok) {
        const data = await bookingRes.json();
        errEl.textContent = data.detail || 'Failed to create bookings';
        errEl.style.display = 'block';
        return;
    }

    window.location.href = '/dashboard';
});
