document.addEventListener('DOMContentLoaded', () => {
    const modal = document.getElementById('booking-modal');
    const closeBtn = document.querySelector('.close-btn');
    const serviceNameSpan = document.getElementById('modal-service-name');
    const form = document.getElementById('booking-form');

document.addEventListener("DOMContentLoaded", () => {
  const hero = document.querySelector(".hero-section");
  const bg = hero.getAttribute("data-bg");
  hero.style.backgroundImage = `url('${bg}')`;
});


    document.querySelectorAll('.book-btn').forEach(button => {
        button.addEventListener('click', (e) => {
            e.preventDefault();
            const serviceId = e.target.getAttribute('data-service-id');
            const serviceName = e.target.getAttribute('data-service-name');
            serviceNameSpan.textContent = serviceName;
            document.getElementById('service-id-input').value = serviceId;
            form.action = `/book/${serviceId}`;
            modal.style.display = 'block';
        });
    });

    closeBtn.addEventListener('click', () => modal.style.display = 'none');
    window.addEventListener('click', (e) => { if(e.target === modal) modal.style.display = 'none'; });
});

