// Live søgning i tabellen
document.getElementById("searchInput").addEventListener("keyup", function() {
    let filter = this.value.toLowerCase();
    let rows = document.querySelectorAll("#moviesTable tbody tr");

    rows.forEach(row => {
        let text = row.innerText.toLowerCase();
        row.style.display = text.includes(filter) ? "" : "none";
    });
});

// Scroll-to-top knap
let scrollBtn = document.getElementById("scrollTopBtn");

window.onscroll = function() {
    scrollBtn.style.display = (document.body.scrollTop > 200 || document.documentElement.scrollTop > 200) ? "block" : "none";
};

scrollBtn.onclick = function() {
    window.scrollTo({ top: 0, behavior: "smooth" });
};
