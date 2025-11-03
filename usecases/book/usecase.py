from typing import Generic, TypeVar, Protocol

InputType = TypeVar("I")  # Tipo para os parâmetros de entrada
OutputType = TypeVar("O")  # Tipo para os parâmetros de saída


class UseCase(Protocol, Generic[InputType, OutputType]):
    def execute(self, param: InputType) -> OutputType:
        ...
