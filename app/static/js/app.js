// Reserved for progressive enhancements. Core forms work without JavaScript.
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.alert').forEach((item) => {
    item.setAttribute('role', 'status');
  });
});
