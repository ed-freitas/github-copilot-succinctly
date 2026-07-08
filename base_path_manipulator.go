package main

import (
    "fmt"
    "os"
)

type PathManipulator interface {
    Exists() bool
    Copy(destination string) (string, error)
    Move(destination string) (string, error)
    Rename(newName string) (string, error)
    Delete() error
}

type BasePathManipulator struct {
    Path string
}

func NewBasePathManipulator(path string) *BasePathManipulator {
    return &BasePathManipulator{Path: path}
}

func (b *BasePathManipulator) Exists() bool {
    _, err := os.Stat(b.Path)
    return err == nil
}

func (b *BasePathManipulator) Copy(destination string) (string, error) {
    return "", fmt.Errorf("Copy is not implemented for BasePathManipulator")
}

func (b *BasePathManipulator) Move(destination string) (string, error) {
    return "", fmt.Errorf("Move is not implemented for BasePathManipulator")
}

func (b *BasePathManipulator) Rename(newName string) (string, error) {
    return "", fmt.Errorf("Rename is not implemented for BasePathManipulator")
}

func (b *BasePathManipulator) Delete() error {
    return fmt.Errorf("Delete is not implemented for BasePathManipulator")
}
