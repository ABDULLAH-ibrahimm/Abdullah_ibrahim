</main>
<footer class="site-footer">
    <p><?= e(SITE_NAME) ?> &middot; MIS423 Web Based Applications project &middot; Catalog demo built with PHP &amp; MySQL</p>
</footer>
<script>
/* Language / orientation switch: stored in a cookie so it is kept on every page. */
(function () {
    var select = document.getElementById('lang');
    if (select) {
        select.addEventListener('change', function () {
            document.cookie = 'lang=' + this.value + '; path=/; max-age=31536000; SameSite=Lax';
            document.documentElement.lang = this.value;
            document.documentElement.dir = this.value === 'ar' ? 'rtl' : 'ltr';
        });
    }

    /* Product page image gallery: click a thumbnail to show it as the main image. */
    var main = document.getElementById('main-image');
    document.querySelectorAll('.thumbs button').forEach(function (btn) {
        btn.addEventListener('click', function () {
            main.src = btn.dataset.src;
            document.querySelectorAll('.thumbs button').forEach(function (b) { b.classList.remove('active'); });
            btn.classList.add('active');
        });
    });
})();
</script>
</body>
</html>
