
    LaunchedEffect(Unit) {
        if (page == "Splash") {
            val loggedIn = async { auth.startSession() }
            delay(1200)
            resetTo(if (loggedIn.await()) "Home" else "Welcome")
        } else if (page !in listOf("Welcome", "Login", "Register") && profile == null) {
            // Android restarted the app on an inner page: check the session again.
            if (!auth.startSession()) resetTo("Welcome")
        }
    }

    when (page) {

        "Splash" -> SplashScreen()

        "Welcome" -> WelcomeScreen(
            onLogin = { openAuth("Login") },
