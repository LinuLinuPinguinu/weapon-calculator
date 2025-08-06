// Admin panel functionality
document.addEventListener('DOMContentLoaded', function() {
    // Add confirmation to delete actions
    const deleteButtons = document.querySelectorAll('.btn-delete');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('Sigur doriți să ștergeți acest element?')) {
                e.preventDefault();
            }
        });
    });
    
    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => {
                alert.remove();
            }, 300);
        }, 5000);
    });
});

// Copy key to clipboard functionality
function copyKey(key) {
    navigator.clipboard.writeText(key).then(() => {
        // Show temporary success message
        const originalText = event.target.textContent;
        event.target.textContent = 'Copiat!';
        event.target.style.color = '#28a745';
        
        setTimeout(() => {
            event.target.textContent = originalText;
            event.target.style.color = '';
        }, 2000);
    });
}

// Add click handlers to all key codes
document.addEventListener('DOMContentLoaded', function() {
    const keyCodes = document.querySelectorAll('code');
    keyCodes.forEach(code => {
        code.style.cursor = 'pointer';
        code.title = 'Click pentru a copia';
        code.addEventListener('click', function() {
            copyKey(this.textContent);
        });
    });
});
