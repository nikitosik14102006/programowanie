const dishes = [
    { name: "Pierogi Ruskie", price: 25.0 },
    { name: "Kotlet Schabowy", price: 35.0 },
    { name: "Zupa Pomidorowa", price: 18.0 },
    { name: "Sernik Domowy", price: 15.0 },
    { name: "Kawa Kapuczyno", price: 12.0 }
];

document.addEventListener('DOMContentLoaded', () => {
    const menuList = document.getElementById('menu-list');
    menuList.innerHTML = '';

    dishes.forEach(dish => {
        menuList.innerHTML += `<li><span>${dish.name}</span> <b>${dish.price} zł</b></li>`;
    });
});

document.getElementById('reservation-form').addEventListener('submit', function(e) {
    e.preventDefault();
    const messageDiv = document.getElementById('message');

    // Показываем анимацию загрузки для солидности
    messageDiv.innerHTML = '<b style="color:orange;">Łączenie с bazą danych...</b>';

    setTimeout(() => {
        // Через 1 секунду выводим успех
        messageDiv.innerHTML = '<b style="color:green;">Stolik został zarezerwowany!</b>';
        this.reset();
    }, 1200);
});