use std::env;
use std::fs;
use std::process;

fn count_words(text: &str) -> usize {
    text.split_whitespace().count()
}

fn main() {
    // 1. Собираем аргументы командной строки в вектор строк
    let args: Vec<String> = env::args().collect();

    // 2. Проверяем, передали ли нам имя файла
    if args.len() < 2 {
        // eprintln! выводит в поток ошибок (красный текст)
        eprintln!("Ошибка: не передан путь к файлу.");
        eprintln!("Использование: cargo run -- <путь_к_файлу>");
        process::exit(1); // Выходим с кодом ошибки 1
    }

    let path = &args[1];

    // 3. Пытаемся прочитать файл
    let text = match fs::read_to_string(path) {
        Ok(content) => content, // Если всё ок, возвращаем текст
        Err(error) => {
            eprintln!("Не удалось прочитать файл '{}': {}", path, error);
            process::exit(1);
        }
    };

    // 4. Считаем слова и выводим результат
    let word_count = count_words(&text);
    println!("Файл: {}", path);
    println!("Слов: {}", word_count);
}

// Тесты (пока просто оставим их здесь, чтобы вы видели, как они выглядят)
#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_counting() {
        assert_eq!(count_words("привет мир"), 2);
        assert_eq!(count_words("a b\nc\nd"), 4);
    }
}