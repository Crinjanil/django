const slides = document.querySelector('.slides')

const slideCount = document.querySelectorAll('.slide').length

const prevButton = document.querySelector('.prev')
const nextButton = document.querySelector('.next')

const slider = document.querySelector('.slider')

let currentIndex = 0
let autoPlayInterval

function goToSlide(index) {
	if (index < 0) {
		index = slideCount - 1
	} else if (index >= slideCount) {
		index = 0
	}

	currentIndex = index
	slides.style.transform = `translateX(${-index * 120}%)`
}

prevButton.addEventListener('click', () => {
	goToSlide(currentIndex - 1)
})

nextButton.addEventListener('click', () => {
	goToSlide(currentIndex + 1)
})

function startAutoPlay() {
	autoPlayInterval = setInterval(() => {
		goToSlide(currentIndex + 1)
	}, 3000)
}

function stopAutoPlay() {
	clearInterval(autoPlayInterval)
}
startAutoPlay()

slider.addEventListener('mouseenter', stopAutoPlay)

slider.addEventListener('mouseleave', startAutoPlay)
