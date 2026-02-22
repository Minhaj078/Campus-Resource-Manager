// Campus Resource Manager — Main JS

let sidebarCollapsed = false;

function toggleSidebar() {
    const sidebar = document.getElementById('sidebar');
    const wrapper = document.getElementById('mainWrapper');
    sidebarCollapsed = !sidebarCollapsed;
    sidebar.classList.toggle('collapsed', sidebarCollapsed);
    wrapper.classList.toggle('collapsed', sidebarCollapsed);
    localStorage.setItem('sidebarCollapsed', sidebarCollapsed);
}

// Restore sidebar state
document.addEventListener('DOMContentLoaded', () => {
    const saved = localStorage.getItem('sidebarCollapsed');
    if (saved === 'true') {
        document.getElementById('sidebar')?.classList.add('collapsed');
        document.getElementById('mainWrapper')?.classList.add('collapsed');
        sidebarCollapsed = true;
    }

    // Auto-dismiss flash messages
    document.querySelectorAll('.flash').forEach(f => {
        setTimeout(() => {
            f.style.transition = 'all 0.3s';
            f.style.opacity = '0';
            f.style.transform = 'translateX(100%)';
            setTimeout(() => f.remove(), 300);
        }, 4000);
    });

    // Animate KPI counters
    document.querySelectorAll('.kpi-value').forEach(el => {
        const target = parseInt(el.textContent.replace(/[^0-9]/g, ''));
        if (!isNaN(target) && target > 0) {
            animateCounter(el, target);
        }
    });

    // Animate progress bars
    document.querySelectorAll('[style*="width:"]').forEach(el => {
        const w = el.style.width;
        el.style.width = '0%';
        requestAnimationFrame(() => {
            el.style.transition = 'width 0.8s ease';
            el.style.width = w;
        });
    });
});

function animateCounter(el, target, duration = 800) {
    const start = performance.now();
    const orig = el.textContent;
    const update = (now) => {
        const progress = Math.min((now - start) / duration, 1);
        const ease = 1 - Math.pow(1 - progress, 3);
        el.textContent = Math.round(ease * target);
        if (progress < 1) requestAnimationFrame(update);
        else el.textContent = orig;
    };
    requestAnimationFrame(update);
}

// Global search (basic client-side filter)
document.getElementById('globalSearch')?.addEventListener('input', function() {
    // Could be extended to call a search API
    console.log('Search:', this.value);
});
