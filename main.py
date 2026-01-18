from pydub import AudioSegment
import speech_recognition as sr
def mp3_to_wav(mp3_file, wav_file):
    # MP3 파일을 WAV 파일로 변환
    audio = AudioSegment.from_mp3(mp3_file)
    audio.export(wav_file, format="wav")
def speech_to_text(wav_file):
    recognizer = sr.Recognizer()
    
    with sr.AudioFile(wav_file) as source:
        # 음성 데이터 인식
        audio_data = recognizer.record(source)
        try:
            # 구글 음성 인식 서비스 사용
            text = recognizer.recognize_google(audio_data)
            return text
        except sr.UnknownValueError:
            return "음성을 인식할 수 없습니다."
        except sr.RequestError:
            return "음성 인식 서비스에 접근할 수 없습니다."
# 파일 경로 설정
mp3_file_path = r'C:\Users\owner\Desktop\Coqui XTTS\무제.wav'
wav_file_path = r'C:\Users\owner\Desktop\stt\converted_audio.wav'
# MP3를 WAV로 변환
mp3_to_wav(mp3_file_path, wav_file_path)
# WAV를 텍스트로 변환
text = speech_to_text(wav_file_path)
print("변환된 텍스트:", text)
