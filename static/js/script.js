/*
==========================================================
AI Financial Advisor
Global JavaScript
==========================================================
*/

// ======================================================
// Show / Hide Password
// ======================================================

function togglePassword(inputId, iconContainer) {

    const input = document.getElementById(inputId);

    const icon = iconContainer.querySelector("i");

    if (input.type === "password") {

        input.type = "text";

        icon.classList.remove("fa-eye");
        icon.classList.add("fa-eye-slash");

    } else {

        input.type = "password";

        icon.classList.remove("fa-eye-slash");
        icon.classList.add("fa-eye");
    }
}


// ======================================================
// Confirm Password Validation
// ======================================================

function validatePassword() {

    const password = document.getElementById("password");

    const confirmPassword = document.getElementById("confirm_password");

    if (!password || !confirmPassword)
        return true;

    if (password.value !== confirmPassword.value) {

        alert("Passwords do not match.");

        confirmPassword.focus();

        return false;
    }

    return true;
}


// ======================================================
// Email Validation
// ======================================================

function validateEmail(email) {

    const pattern =
        /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    return pattern.test(email);

}


// ======================================================
// Phone Validation
// ======================================================

function validatePhone(phone) {

    const pattern =
        /^[6-9]\d{9}$/;

    return pattern.test(phone);

}


// ======================================================
// Registration Form Validation
// ======================================================

function validateRegisterForm() {

    const email =
        document.querySelector("input[name='email']").value.trim();

    const phone =
        document.querySelector("input[name='phone']").value.trim();

    if (!validateEmail(email)) {

        alert("Enter a valid email address.");

        return false;

    }

    if (!validatePhone(phone)) {

        alert("Enter a valid 10-digit phone number.");

        return false;

    }

    return validatePassword();

}


// ======================================================
// Auto Hide Flash Messages
// ======================================================

window.addEventListener("load", function () {

    const alerts =
        document.querySelectorAll(".alert");

    alerts.forEach(function (alertBox) {

        setTimeout(function () {

            alertBox.style.opacity = "0";

            alertBox.style.transition = "0.5s";

            setTimeout(function () {

                alertBox.remove();

            }, 500);

        }, 4000);

    });

});