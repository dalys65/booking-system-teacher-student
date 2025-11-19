// Wait until the page is fully loaded
document.addEventListener("DOMContentLoaded", function() {
  
    // Select your form and fields
    const form = document.querySelector("form");
    const startTime = document.getElementById("id_start_time");
    const endTime = document.getElementById("id_end_time");
    const date = document.getElementById("id_date");
  
    // When the user submits the form
    form.addEventListener("submit", function (e) {
        const today = new Date();
        const selectedDate = new Date(date.value);
        const [startHours, startMinutes] = startTime.value.split(":");
        const [endHours, endMinutes] = endTime.value.split(":");
    
        const start = new Date(selectedDate);
        start.setHours(startHours, startMinutes);
    
        const end = new Date(selectedDate);
        end.setHours(endHours, endMinutes);
    
        // 1️⃣ Check date in the past
        if (selectedDate < today.setHours(0, 0, 0, 0)) {
          alert("Date cannot be in the past.");
          e.preventDefault();
          return;
        }
    
        // 2️⃣ Check start/end order
        if (start >= end) {
          alert("Start time must be before end time.");
          e.preventDefault();
          return;
        }
    
        // 3️⃣ Check if start time is in the past (for today)
        const now = new Date();
        if (
          selectedDate.toDateString() === now.toDateString() && // same day
          start < now
        ) {
          alert("Start time cannot be in the past for today.");
          e.preventDefault();
          return;
        }
      });
    });