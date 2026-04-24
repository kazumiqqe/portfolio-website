// Ждем пока страница полностью загрузится
document.addEventListener('DOMContentLoaded', function() {
    
    // Находим все карточки проектов
    const projectCards = document.querySelectorAll('.project-card');
    
    // Для каждой карточки добавляем обработчик клика
    projectCards.forEach(card => {
        card.addEventListener('click', function() {
            // Переключаем класс 'active' (если есть - убираем, если нет - добавляем)
            this.classList.toggle('active');
        });
    });
    
});
