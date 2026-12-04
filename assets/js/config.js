// Central configuration for the FitZone static frontend.
// Change API_BASE_URL when the Django backend is deployed to another host.
window.SPORT_CONFIG = Object.assign({}, window.SPORT_CONFIG || {}, {
  API_BASE_URL: "https://django-sport.iran.liara.run/api/club"
});
