---
title: Cộng cả bậc một lúc
form: 2
quote: "Hôm nay x đi vắng. Xin để lại con số ở cửa."
by: "Bảng đen trước nhà bà trông bậc thang"
---

Dưới chân bậc thang bến cảng có nhà của bà trông bậc thang, và cạnh cửa treo một tấm bảng đen. Bà đã chép bậc thứ tư của bậc thang lên đó. Các viên đá của bậc này ghi $1$, $4$, $6$, $4$ và $1$. Nhưng trên bảng, chúng đứng thành một dòng, xen giữa là những chữ cái:

$$1+4x+6x^2+4x^3+x^4$$

"$x$ là gì ạ?" Oliver hỏi.

"Đi vắng rồi," bà cụ đáp. "Cháu muốn thay số nào vào thì thay."

Alice mang theo một câu hỏi. Cô muốn cộng cả một bậc mà không phải nhìn từng viên đá. Cô ngắm tấm bảng một lúc và nghĩ, có lẽ câu trả lời đã nằm sẵn ở đó, chỉ cần thay đúng số vào.

## Bốn tay chèo viết một công thức

Ở chương 7 của tập F1, hai bạn đã nhân hết những lũy thừa như $(a+b)^3$. Dòng chữ trên bảng cũng thuộc loại ấy. Đó là $(1+x)^4$, tích của bốn dấu ngoặc, và ở bậc thứ tư thì các tay chèo trên bến giúp ta thấy vì sao. Hãy phát cho mỗi tay chèo A, B, C, D một dấu ngoặc $(1+x)$. Ai ở lại trên bến thì lấy số $1$ trong dấu ngoặc của mình. Ai xuống thuyền thì lấy chữ $x$. Rồi cả bốn nhân những thứ vừa lấy với nhau.

![Hình 1. Đội BD lấy x hai lần nên cho x². Có sáu đội như thế, vì vậy trước x² là số 6.](figs/01-vi.svg)

Đội hai người lúc nào cũng cho $x^2$, bất kể đó là ai. Có $6$ đội như thế, nên trước $x^2$ là số $6$. Mỗi số khác của bậc này cũng tìm được chỗ của mình theo cách ấy. Đó là **định lý nhị thức**, đúng cho mọi bậc của bậc thang và cho mọi số $x$:

$$(1+x)^4=1+4x+6x^2+4x^3+x^4.$$

Vế trái thì ngắn. Vế phải là cả một bậc. Và hai vế bằng nhau, dù ta thay số nào vào chỗ $x$.

## Số một

Alice xóa hết các chữ $x$ trên bảng rồi viết số $1$ vào đó. Vế phải chỉ còn lại các viên đá. Vế trái là $(1+1)^4$.

$$1+4+6+4+1=2^4=16$$

Đó là số tất cả các đội lập được từ bốn tay chèo, từ thuyền trống cho đến thuyền đủ cả bốn người. Số ấy bằng $2\cdot2\cdot2\cdot2$, vì mỗi tay chèo hoặc đi hoặc ở. Tổng của một bậc thì hai bạn đã biết từ trước. Nhưng tấm bảng còn cho được nhiều hơn, vì đâu phải chỉ có số $1$.

## Trừ một

"Nếu cứ cộng một viên lại trừ một viên thì sao?" Alice hỏi, rồi viết $-1$. Khi ấy $x^2$ và $x^4$ thành $1$, còn $x$ và $x^3$ thành $-1$. Vế trái là $(1-1)^4$, tức là $0$.

$$1-4+6-4+1=0$$

Vậy số đội có số người chẵn bằng số đội có số người lẻ, mỗi loại $8$ đội. Một tổng đổi dấu lần lượt như thế gọi là **tổng đan dấu**.

Oliver muốn thấy điều ấy ngay trên bến, và bà cụ chỉ cần đến tay chèo D. Nếu D đang ở trên thuyền thì D bước lên bến. Nếu D đang ở trên bến thì D bước xuống thuyền. Đằng nào đội cũng bớt hoặc thêm một người, nên đội chẵn thành đội lẻ và đội lẻ thành đội chẵn. Làm hai lần thì mọi thứ lại như cũ. Vậy $16$ đội ghép thành $8$ cặp, và trong mỗi cặp có một đội chẵn, một đội lẻ.

![Hình 2. Tay chèo D bước xuống thuyền hoặc bước lên bến. Trong mỗi cặp có một đội chẵn (xanh) và một đội lẻ (cam).](figs/02-vi.svg)

"Vậy bậc nào cũng cho $0$," Oliver nói. Gần như bậc nào cũng thế. Bậc trên cùng chỉ có một số $1$, chẳng có gì để trừ. Ở đó không có tay chèo nào để bước xuống hay bước lên. Muốn ghép cặp thì cần ít nhất một tay chèo, nên quy tắc này bắt đầu từ bậc $1$.

Nếu dừng quá sớm thì sao? Ở bậc $6$, tổng đan dấu bắt đầu bằng $1-6+15$, và kết quả là $10$. Số ấy cũng là một viên đá. Viên đá này nằm ở bậc $5$, và quy luật cộng cho biết lý do. Mỗi viên đá ở bậc $6$ là tổng của hai viên ngay trên nó:

$$1-(1+5)+(5+10)=10.$$

Số $1$ khử số $1$, số $5$ khử số $5$. Chỉ còn lại số cuối cùng.

![Hình 3. Tổng đan dấu ở bậc 6 dừng lại ở số 15. Mỗi viên đá tách thành hai viên ngay trên, và mọi thứ khử nhau, trừ số 10.](figs/03-vi.svg)

::: {.verse}
**Hôm nay x đi vắng**

| Hôm nay x vắng nhà rồi,
| Ai qua để số vào nơi x nằm.
| Một sang trước nhất hỏi thăm:
| Bên sông mười sáu đội chăm chỉ chờ.
| Trừ đi một nữa, ai ngờ
| Chẵn đi với lẻ, bến giờ trống không.
| Số hai đặt ghế hai hông,
| Tám mươi mốt cách, thuyền đông rộn ràng.
:::

## Số hai và số mười

Với $x=2$, vế trái là $3^4=81$. Vậy $81$ đếm cái gì? Giả sử thuyền có hai băng ghế, một bên trái, một bên phải, và băng nào cũng đủ dài cho tất cả. Bây giờ mỗi người trên thuyền còn chọn thêm một băng ghế. Đội hai người có $2\cdot2=4$ cách chọn.

| Số người trên thuyền | Số đội | Số cách chọn ghế | Tất cả |
|---|---|---|---|
| $0$ | $1$ | $1$ | $1$ |
| $1$ | $4$ | $2$ | $8$ |
| $2$ | $6$ | $4$ | $24$ |
| $3$ | $4$ | $8$ | $32$ |
| $4$ | $1$ | $16$ | $16$ |

Cột cuối có tổng bằng $81$. Nhưng cũng có thể hỏi thẳng từng tay chèo: ở trên bến, ghế trái hay ghế phải? Bốn tay chèo, mỗi người có ba câu trả lời, cho $3\cdot3\cdot3\cdot3=81$.

Với $x=10$, tấm bảng làm được một trò nho nhỏ. Dòng chữ thành $1+40+600+4000+10\,000$, tức là $14\,641$. Các viên đá $1$, $4$, $6$, $4$, $1$ hiện ra thành các chữ số của $11^4$. Oliver thử ngay bậc kế tiếp và chờ thấy $1\,5\,10\,10\,5\,1$. Nhưng một chữ số không thể lớn hơn $9$. Số $10$ phải nhớ $1$ sang hàng bên trái, nên $11^5$ là $161\,051$. Đẳng thức vẫn đúng. Chỉ có các chữ số là không còn giống các viên đá nữa.

![Hình 4. Bậc 4 đọc được thành một số. Ở bậc 5 có hai viên đá quá lớn đối với một chữ số nên phải nhớ.](figs/04-vi.svg)

| Thay vào | Vế ngắn ở bậc $4$ | Tổng đếm cái gì |
|---|---|---|
| $1$ | $2^4=16$ | mọi đội |
| $-1$ | $0^4=0$ | số đội chẵn trừ số đội lẻ |
| $2$ | $3^4=81$ | các đội ngồi trên hai băng ghế |
| $10$ | $11^4=14\,641$ | chẳng đếm gì trên bến, nhưng dễ viết |

## Một đội có bao nhiêu người?

$16$ đội lại đứng trên bến. Trung bình mỗi đội có mấy người? Muốn biết thì cộng số người của mọi đội rồi chia cho $16$.

Có thể cộng mà không cần danh sách. Cho mỗi đội chọn một người cầm lái trong số người của đội. Đội $k$ người có $k$ cách chọn, nên số tất cả các cặp gồm một đội và một người cầm lái đúng bằng tổng số người của mọi đội. Bây giờ hãy bắt đầu từ người cầm lái. Có $4$ tay chèo có thể cầm lái, còn ba người kia ai cũng tùy ý đi hoặc ở, cho $2\cdot2\cdot2=8$ cách. Vậy tổng là $4\cdot8=32$, và có thể thử lại bằng các viên đá: $0\cdot1+1\cdot4+2\cdot6+3\cdot4+4\cdot1=32$. Trung bình là $\frac{32}{16}=2$, một nửa của bốn tay chèo.

![Hình 5. Mười sáu đội xếp theo số người. Tấm ván thăng bằng ở số 2.](figs/05-vi.svg)

Với $n$ tay chèo, cũng theo cách ấy ta được một nửa của $n$. Nhưng phần lớn các đội có ở gần khoảng giữa không? Với $100$ tay chèo thì tính được: cứ $100$ đội có khoảng $96$ đội gồm từ $40$ đến $60$ người. Tổng ấy gồm $21$ viên đá của bậc $100$, và máy đã cộng giúp. Nếu vẽ một bậc nằm thật sâu, mỗi viên đá là một cột, thì đỉnh các cột đi theo một đường cong hình quả chuông. Vì sao như vậy thì ở đây ta tạm tin. Chương 11 của tập P1 sẽ cho biết lý do.

## Con đường đã đi

![Hình 6. Một dòng chữ trên bảng, và những số có thể thay vào.](figs/06-vi.svg)

Tối đến, bà cụ lau sạch bảng rồi viết bậc kế tiếp lên. Chữ $x$ lại về chỗ cũ, và tấm bảng chẳng biết con số nào. Chính vì thế mà số nào cũng thay vào được.

Vậy là các đội tụ lại quanh khoảng giữa. Thế thì viên đá ở chính giữa một bậc phải là viên lớn nhất, và Oliver sẵn sàng đánh cược rằng với một trăm tay chèo, phần lớn các đội có đúng năm mươi người. Bạn có dám nhận lời không?

## Bí mật toán học

> **Định lý nhị thức.** Với mọi số nguyên $n\ge0$ và mọi số $x$ ta có
>
> $$(1+x)^n=\binom n0+\binom n1x+\binom n2x^2+\dots+\binom nnx^n.$$
>
> **Cả một bậc.** Với $x=1$, tổng của bậc $n$ là $2^n$.
>
> **Tổng đan dấu.** Với $n\ge1$ ta có
>
> $$\binom n0-\binom n1+\binom n2-\dots+(-1)^n\binom nn=0.$$
>
> Vậy các số ở vị trí chẵn và các số ở vị trí lẻ đều có tổng bằng $2^{n-1}$.
>
> **Tổng đan dấu dừng sớm.** Với $n\ge1$ và $0\le m<n$ ta có
>
> $$\binom n0-\binom n1+\dots+(-1)^m\binom nm=(-1)^m\binom{n-1}m.$$
>
> **Tổng số người của mọi đội.** Với $n\ge1$ ta có
>
> $$1\binom n1+2\binom n2+\dots+n\binom nn=n\,2^{n-1}.$$
>
> **Trung bình.** Một đội lấy từ $n$ tay chèo có trung bình $\frac n2$ người, nếu cả $2^n$ đội được tính như nhau. Trung bình của bình phương khoảng cách đến $\frac n2$ là $\frac n4$.
>
> Hệ số nhị thức $\binom nk$ là số đội $k$ người chọn từ $n$ tay chèo. Thừa số $(-1)^m$ bằng $1$ khi $m$ chẵn và bằng $-1$ khi $m$ lẻ. Câu cuối cùng suy ra từ một phép đếm nữa, với một người cầm lái và một người khác giữ chuông, cho $n(n-1)2^{n-2}$ cách giao hai việc. Với $n=4$, bạn có thể thử lại bằng các viên đá: bình phương các khoảng cách là $4,1,0,1,4$, và $4\cdot1+1\cdot4+0\cdot6+1\cdot4+4\cdot1=16$, chia đều cho $16$ đội thì mỗi đội được $1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Định lý nhị thức | Mỗi tay chèo lấy $1$ hoặc $x$ từ một dấu ngoặc | Chứa cả một bậc trong một công thức |
| Thay $1$ | Mọi đội đứng trên bến | Cộng cả một bậc |
| Thay $-1$ | Tay chèo D bước xuống hoặc bước lên | So sánh chẵn với lẻ |
| Thay $2$ | Hai băng ghế | Đếm khi mỗi thứ được chọn còn có thêm hai lựa chọn |
| Trung bình | Mỗi đội chọn một người cầm lái | Cộng số người mà không cần danh sách |

## Thử nghĩ xem

1. Ở bậc $5$, tổng đan dấu là $1-5+10-10+5-1$. Vì sao ở đây nhìn qua là biết ngay kết quả bằng $0$, chẳng cần tay chèo nào bước lên bước xuống? Và vì sao cách ấy không giúp được gì ở bậc $4$?
2. Nếu thuyền có bốn băng ghế thì có gì thay đổi? Tổng của $\binom6k\,4^k$ với mọi $k$ từ $0$ đến $6$ bằng bao nhiêu?
3. Vì sao ghép cặp bằng tay chèo A thay cho tay chèo D cũng được? Các cặp có giống nhau không?

::: {.answers}
**Lời giải.** 1. Bậc nào cũng đọc xuôi hay đọc ngược đều giống nhau, và ở đây một viên đá với viên đối xứng của nó mang dấu trái nhau: $1$ và $-1$, $-5$ và $5$, $10$ và $-10$. Chúng khử nhau. Ở bậc $4$, hai viên đối xứng mang cùng dấu, chẳng hạn $1$ và $1$, còn số $6$ thì không có viên nào ghép cặp. Khi ấy phải nhờ tay chèo bước lên bước xuống, hoặc nhờ $(1-1)^4$. 2. Mỗi tay chèo có năm câu trả lời: ở trên bến, hoặc một trong bốn băng ghế. Thay $x=4$ vào dòng chữ của bậc $6$, ta được $5^6=15\,625$. 3. Tay chèo nào cũng dùng được, vì số người của đội luôn thay đổi đúng một. Nhưng các cặp thì khác. Với D, đội AB ghép với đội ABD, còn với A thì đội AB ghép với đội B. Lần nào cũng có $8$ cặp gồm một đội chẵn và một đội lẻ.
:::

## Ghi chú lịch sử

**Lũy thừa nhờ phép cộng.** Abu Bakr al-Karaji nghiên cứu lũy thừa của các tổng cách đây khoảng một nghìn năm. Ông tính $(a+b)^3$ và $(a+b)^4$, rồi mô tả cách dựng mỗi cột số từ cột đứng trước: đặt số một ở đầu, rồi cộng hai số cạnh nhau. Bản mô tả ấy đi tới $(a+b)^5$. Ta biết được đoạn văn này nhờ al-Samawal chép lại về sau. Các số trong những cột của ông chính là những viên đá của bậc thang bến cảng, và nhờ chúng ta viết ra được một lũy thừa mà không phải nhân.

*Nguồn: MacTutor, "Abu Bekr ibn Muhammad ibn al-Husayn Al-Karaji", https://mathshistory.st-andrews.ac.uk/Biographies/Al-Karaji/*
