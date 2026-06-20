// TASK Club - Main JS
document.addEventListener('DOMContentLoaded', () => {
    // Close mobile nav on link click
    document.querySelectorAll('.navbar-links a').forEach(link => {
        link.addEventListener('click', () => {
            document.querySelector('.navbar-links')?.classList.remove('open');
        });
    });
});
