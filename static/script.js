let searchBtn = document.querySelector('#search-btn');
let searchBar = document.querySelector('.search-bar-container');

let formBtn = document.querySelector('#login-btn'); // Only exists if not logged in
let loginForm = document.querySelector('.login-form-container');
let formClose = document.querySelector('#form-close');

let header = document.querySelector('.header');

window.onscroll = () => {
    // Hide search bar on scroll
    searchBar.classList.remove('active');
    
    // Sticky header
    if(window.scrollY > 20){
        header.classList.add('active');
    }else{
        header.classList.remove('active');
    }
}

// Search bar toggle
if(searchBtn) {
    searchBtn.addEventListener('click', () => {
        searchBar.classList.toggle('active');
    });
}

let searchForm = document.querySelector('#search-form');
if(searchForm) {
    searchForm.addEventListener('submit', (e) => {
        e.preventDefault();
        let query = document.querySelector('#search-bar').value;
        if(query.trim() === '') return;
        alert(`Search results for: ${query} (Mock)`);
        searchBar.classList.remove('active');
        document.querySelector('#search-bar').value = '';
    });
}

// Modal Toggle
if(formBtn) {
    formBtn.addEventListener('click', () => {
        loginForm.classList.add('active');
    });
}
if(formClose) {
    formClose.addEventListener('click', () => {
        loginForm.classList.remove('active');
    });
}

// Toggle Signup/Login views inside Modal
let showSignup = document.querySelector('#show-signup');
let showLogin = document.querySelector('#show-login');
let loginEl = document.querySelector('#login-form-el');
let signupEl = document.querySelector('#signup-form-el');

if(showSignup && showLogin) {
    showSignup.addEventListener('click', () => {
        loginEl.style.display = 'none';
        signupEl.style.display = 'block';
    });
    showLogin.addEventListener('click', () => {
        signupEl.style.display = 'none';
        loginEl.style.display = 'block';
    });
}

// Execute Login using Fetch
if(loginEl) {
    loginEl.addEventListener('submit', async (e) => {
        e.preventDefault();
        let email = document.querySelector('#login-email').value;
        let psw = document.querySelector('#login-password').value;

        try {
            let res = await fetch('/login', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email: email, password: psw })
            });
            let data = await res.json();
            
            if(data.success) {
                window.location.reload(); // reload to show logged in state
            } else {
                alert(data.message || 'Login failed.');
            }
        } catch(err) {
            console.error(err);
            alert("An error occurred during login.");
        }
    });
}

// Execute Signup using fetch
if(signupEl) {
    signupEl.addEventListener('submit', async (e) => {
        e.preventDefault();
        let email = document.querySelector('#signup-email').value;
        let psw = document.querySelector('#signup-password').value;

        try {
            let res = await fetch('/signup', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email: email, password: psw })
            });
            let data = await res.json();
            
            if(data.success) {
                window.location.reload(); // login and jump
            } else {
                alert(data.message || 'Signup failed.');
            }
        } catch(err) {
            console.error(err);
            alert("An error occurred during signup.");
        }
    });
}

// Booking Form Logic
let bookForm = document.querySelector('#book-form');
if(bookForm) {
    bookForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Check global var defined in index.html
        if(typeof isLoggedIn !== 'undefined' && !isLoggedIn) {
            alert("You must be logged in to book!");
            if(loginForm) loginForm.classList.add('active');
            return;
        }

        let where = document.querySelector('#book-where').value;
        let guests = document.querySelector('#book-guests').value;
        let arrival = document.querySelector('#book-arrival').value;
        let leaving = document.querySelector('#book-leaving').value;
        
        try {
            let res = await fetch('/book', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    destination: where,
                    guests: guests,
                    arrival: arrival,
                    leaving: leaving
                })
            });
            let data = await res.json();
            
            if(data.success) {
                alert("Booking Confirmed & Saved in Database!");
                bookForm.reset();
            } else {
                alert(data.message || 'Booking failed.');
            }
        } catch(err) {
            console.error(err);
            alert("Error sending booking.");
        }
    });
}

// Close Modal shortcuts
document.addEventListener('keydown', (e) => {
    if(e.key === "Escape"){
        if(loginForm) loginForm.classList.remove('active');
        if(searchBar) searchBar.classList.remove('active');
    }
});

if(loginForm) {
    loginForm.addEventListener('click', (e) => {
        if(e.target === loginForm){
            loginForm.classList.remove('active');
        }
    });
}

// Hero Slider 
let videoBtn = document.querySelectorAll('.vid-btn');
videoBtn.forEach(btn => {
    btn.addEventListener('click', () => {
        document.querySelector('.controls .active').classList.remove('active');
        btn.classList.add('active');
        let src = btn.getAttribute('data-src');
        let heroImg = document.querySelector('#hero-slider');
        heroImg.style.opacity = 0;
        setTimeout(()=>{
            heroImg.src = src;
            heroImg.style.opacity = 1;
        }, 200);
    });
});
