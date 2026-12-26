
const menuButtons = document.querySelectorAll(".menu-toggle");

menuButtons.forEach((button) => {

    button.addEventListener("click", (event) => {

        event.stopPropagation();

        const currentMenu = button.closest(".dashboard-menu-container");

        // Close all other menus
        document
            .querySelectorAll(".dashboard-menu-container.open")
            .forEach((menu) => {

                if (menu !== currentMenu) {
                    menu.classList.remove("open");
                }

            });

        // Toggle current menu
        currentMenu.classList.toggle("open");
    });

});


/* Close menu when clicking outside */

document.addEventListener("click", () => {

    document
        .querySelectorAll(".dashboard-menu-container.open")
        .forEach((menu) => {

            menu.classList.remove("open");

        });

});


/* Close menu with Escape */

document.addEventListener("keydown", (event) => {

    if (event.key === "Escape") {

        document
            .querySelectorAll(".dashboard-menu-container.open")
            .forEach((menu) => {

                menu.classList.remove("open");

            });

    }

});