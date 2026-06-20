document.addEventListener("DOMContentLoaded", () => {
    // Animasi sederhana untuk badge dan progress bar saat halaman di-load
    const progressBars = document.querySelectorAll('.progress-fill');
    progressBars.forEach(bar => {
        const width = bar.style.width;
        bar.style.width = '0%';
        setTimeout(() => {
            bar.style.transition = 'width 1s ease-in-out';
            bar.style.width = width;
        }, 100);
    });

    // Simulasi aksi tombol "Reset Lifespan"
    const resetBtns = document.querySelectorAll('.btn-reset');
    resetBtns.forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const row = e.target.closest('tr');
            if(row) {
                row.style.opacity = '0.5';
                btn.innerText = 'Resetting...';
                setTimeout(() => {
                    row.style.opacity = '1';
                    row.querySelector('.badge').className = 'badge badge-aman';
                    row.querySelector('.badge').innerText = '0 HM (Baru)';
                    btn.innerText = 'Selesai';
                    btn.classList.remove('btn-primary');
                    btn.classList.add('btn-outline');
                    btn.disabled = true;
                }, 1500);
            }
        });
    });
});
