from abc import ABC, abstractmethod
import random


class PatientGenerator(ABC):
    @abstractmethod
    def generate_patient(self) -> list[int | float]:
        """

        return a list of patient parameters in the following order:
            [height, weight, age, gender, E0, k_d, delay, C50P, gammaP] (Propofol)
            // TODO: Take into accouny other drugs as well, e.g. remifentanil, rocuronium, etc.
        """
        raise NotImplementedError("Subclasses must implement this method.")


class GusPatientGenerator(PatientGenerator):
    """
    Random Patient data generator based on the data from the GUS (Główny Urząd Statystyczny) database of Poland.
    according to master's thesis of Andrzej Chmielewski,
    "Trenażer anestezjologiczny - programowy symulator
    procesu znieczulenia dożylnego z wykorzystaniem
    nieliniowego modelu pacjenta
    Andrzej Chmielewski"
    """

    def generate_patient(self):
        return [
            self._height(),
            self._weight(),
            self._age(),
            self._gender(),
            self._e0(),
            self._k_d(),
            self._delay(),
            self._c50p(),
            self._gamma_p(),
        ]

    def _gender(self) -> int:
        male_count = 18182399
        female_count = 19454109
        return 0 if random.randint(1, male_count + female_count) < male_count else 1

    def _weight(self):
        pass

    def _height(self):
        pass

    def _age(self):
        pass

    def _e0(self):
        pass

    def _k_d(self):
        return 0.456

    def _delay(self):
        return 0

    def _c50p(self):
        pass

    def _gamma_p(self):
        pass
