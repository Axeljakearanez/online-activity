function confirmDelete(idno) {
  if (confirm("Are you sure you want to delete this student?")) {
    window.location.href = "/delete/" + idno;
  }
}

// Preview uploaded image
const imgInput = document.getElementById("imgInput");
const preview = document.getElementById("preview");

if (imgInput) {
  imgInput.addEventListener("change", function () {
    const file = this.files[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = function (e) {
        preview.src = e.target.result;
      };
      reader.readAsDataURL(file);
    }
  });
}

// Prevent saving empty form
function validateForm() {
  const idno = document.getElementById("idno").value.trim();
  const lastname = document.getElementById("lastname").value.trim();
  const firstname = document.getElementById("firstname").value.trim();
  const course = document.getElementById("course").value;
  const level = document.getElementById("level").value;

  if (!idno || !lastname || !firstname || !course || !level) {
    alert("Please fill out all fields before saving!");
    return false;
  }
  return true;
}
