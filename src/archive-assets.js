/* The Pages build lists historical assets served from the public Git repository. */
(() => {
  const registry = window.KIRI_ARCHIVE_ASSETS;
  if (!registry?.paths?.length) return;
  const paths = new Set(registry.paths);
  const site = new URL('./', document.baseURI);
  const originalFetch = window.fetch.bind(window);
  window.fetch = (input, options) => {
    const request = typeof Request !== 'undefined' && input instanceof Request;
    const url = new URL(request ? input.url : input, document.baseURI);
    const relative = url.pathname.slice(site.pathname.length);
    const method = (options?.method || (request ? input.method : 'GET')).toUpperCase();
    if (method === 'GET' && url.origin === site.origin &&
        url.pathname.startsWith(site.pathname) && paths.has(relative)) {
      const archive = new URL(relative, registry.base_url);
      archive.search = url.search;
      return originalFetch(request ? new Request(archive, input) : archive.href, options);
    }
    return originalFetch(input, options);
  };
})();
