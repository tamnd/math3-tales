---
title: Ba mươi và tám
form: 2
quote: "Mua vải, tôi luôn mua dư ra một chút. Như thế khỏi phải biết mình cần bao nhiêu."
by: "Bác thủy thủ, ở tiệm may buồm"
---

Một chiếc võng, theo cách hiểu của bác thủy thủ, thì dài bằng cạnh cánh buồm lớn và rộng bằng cạnh cánh buồm nhỏ. Đi kèm với nó là một miếng vá, mỗi chiều một gang tay. Ai từng ngủ trên võng của bác đều biết miếng vá ấy để làm gì.

Hai cánh buồm cũ của bác hình vuông, cánh lớn mỗi cạnh dài $30$ gang, cánh nhỏ mỗi cạnh $8$ gang. Vậy có $30\cdot30+8\cdot8=964$ ô vải, mỗi ô dài một gang và rộng một gang. Một chiếc võng tốn $30\cdot8=240$ ô, thêm miếng vá là $241$. Mà $4\cdot241=964$. Thế là bác được bốn chiếc võng với bốn miếng vá, không thừa lấy một sợi chỉ. Thiếu chỗ nào thì bác khâu nối chỗ ấy, nên ta chỉ cần đếm số ô vải.

![Hình 1. Hai cánh buồm, và một chiếc võng với miếng vá. Vải của hai cánh buồm đủ cho đúng bốn bộ như thế.](figs/01-vi.svg)

Chuyện như vậy hiếm khi xảy ra. Gọi cạnh của hai cánh buồm là $a$ và $b$ gang, cả hai là số nguyên. Khi đó có $a^2+b^2$ ô vải, một chiếc võng kèm miếng vá tốn $ab+1$ ô, và phép chia phần nhiều là còn dư. Với $5$ và $3$ thì có $34$ ô vải, mỗi bộ võng tốn $16$ ô, và thừa $2$.

Có một mùa đông dài, bác thủy thủ đã thử mọi cặp buồm có cạnh không quá $120$ gang, tất cả là $7260$ cặp. Sáu cặp chia hết, và đây là danh sách của bác.

| Buồm lớn | Buồm nhỏ | Số ô vải | Võng và miếng vá | Được mấy bộ |
|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | 2 | 1 |
| 8 | 2 | 68 | 17 | 4 |
| 27 | 3 | 738 | 82 | 9 |
| 30 | 8 | 964 | 241 | 4 |
| 64 | 4 | 4112 | 257 | 16 |
| 112 | 30 | $13\,444$ | 3361 | 4 |

Cột cuối chỉ có $1$, $4$, $9$ và $16$. Toàn là số chính phương, dù chẳng ai đòi số chính phương cả. Có phải cứ chia hết thì kết quả luôn là số chính phương không? Bạn có thể thử lại một hai hàng bằng bút chì. Rồi trước khi đọc tiếp, hãy tìm xem hai cột đầu có theo quy luật nào không.

## Nửa lời giải thích

Oliver tìm ra một quy luật rất nhanh. $8$ là $2\cdot2\cdot2$, $27$ là $3\cdot3\cdot3$, còn $64$ là $4\cdot4\cdot4$. Vậy thử cho cạnh lớn bằng lập phương của cạnh nhỏ, $a=b^3$. Khi ấy số ô vải là $b^6+b^2$, tức là $b^2$ nhân với $b^4+1$. Mà $b^4+1$ chính là chiếc võng kèm miếng vá. Cho nên kết quả là $b^2$, một số chính phương, và ở đây chuyện ấy không hề tình cờ.

Phép chứng minh này đúng, và nó lo được bốn hàng của danh sách. Nhưng $30$ không phải lập phương của $8$, $112$ cũng không phải lập phương của $30$, mà kết quả vẫn là số chính phương. Ở hai hàng này, hai con số trông chẳng có liên quan gì với nhau.

Giáo sư thì cho rằng $7260$ cặp là đủ rồi.

"Trong nghề của tôi, người ta dừng ở ba," ông nói, "và gọi đó là kinh nghiệm."

Nhưng đó mới chỉ là những cặp không quá $120$, mà buồm thì còn nhiều cỡ lớn hơn. Ta cần một lý do dùng được cho bất kỳ cặp nào chia hết, không phải nhờ đến danh sách. Cách làm ấy có tên là **phương pháp lùi vô hạn**, và để bắt đầu thì chỉ cần hai trong sáu hàng kia.

## Còn ai đứng cạnh số tám được nữa?

Alice gác câu hỏi lớn sang một bên và hỏi một câu nhỏ hơn. Giả sử cánh buồm nhỏ vẫn là $8$ và kết quả vẫn là $4$. Vậy cánh buồm lớn có thể là bao nhiêu? Ta đã biết một đáp số là $30$. Cô bé viết $x$ cho cạnh của cánh buồm lớn.

$$x^2+64=4\cdot(8x+1)$$

Bên phải là $32x+4$. Bớt $4$ và bớt $x^2$ ở cả hai bên, ta được $60=32x-x^2$, nghĩa là

$$x\cdot(32-x)=60.$$

Bây giờ thì có thể nhìn thấy điều đó trên một dải vải dài $32$ gang. Hãy cắt dải vải làm hai đoạn sao cho tích hai độ dài là $60$. Cắt ở $30$ là được, vì $30\cdot2=60$. Nhưng hai đoạn ấy đổi chỗ cho nhau cũng chẳng sao, vì $2\cdot30$ cũng là $60$. Thế nên nếu $x=30$ đúng thì $x=2$ cũng đúng.

![Hình 2. Dải vải dài 32 gang, cắt thành 30 và 2. Nếu một đoạn hợp với số 8 thì đoạn kia cũng hợp.](figs/02-vi.svg)

Chỗ này đáng để ý. Hai cặp $30$, $8$ và $8$, $2$ cho cùng một kết quả, mà cặp thứ hai lại nhỏ hơn. Ta đâu có đi tìm số $2$. Nó là **bạn cặp** của $30$, không mời mà tới, và muốn tìm nó chỉ cần tính $4\cdot8-30=2$.

## Xuống cầu thang

Việc gì làm được một lần thì cứ thử thêm lần nữa. Giữ số $4$, giữ số $2$, và mời số $8$ ra ngoài. Bạn cặp của $8$ là $4\cdot2-8=0$. Vậy cặp tiếp theo là $2$ và $0$. Nghĩa là có một cánh buồm nhỏ chẳng có tí kích thước nào. Bác thủy thủ không thấy lạ, vì sau một trận bão bác cũng từng có một cánh buồm như thế.

![Hình 3. Cầu thang đi xuống từ 30 và 8. Bậc nào cũng giữ nguyên kết quả 4. Ở bậc cuối, một cánh buồm có cạnh bằng 0.](figs/03-vi.svg)

Đến bậc cuối này thì không còn gì phải ngạc nhiên. Số ô vải là $2^2+0^2$. Chiếc võng có chiều rộng $0$, nên chỉ còn lại miếng vá, và miếng vá là $1$ ô. Kết quả là $2^2:1$, đúng bằng bình phương của $2$. Nhưng bậc nào cũng cho cùng một kết quả. Vậy ngay ở bậc trên cùng nó đã là số chính phương, chỉ có điều đứng ở đó thì chưa nhìn ra.

::: {.verse}
**Cầu thang của những cánh buồm**

| Tám và bốn vẫn ngồi đây,
|     Ba mươi bước xuống, hai ngay bước vào.
| Hai ngồi chưa ấm ghế cao,
|     Tám đi, bỗng số không chào ngoài sân.
|
| Xuống không còn bậc để lần,
|     Ở đây phép tính chỉ cần liếc qua.
| Hai lần hai, bốn thôi mà,
|     Trên cao vẫn bốn, ấy là chính phương.
:::

## Cặp nào cũng vậy

Có phải từ mỗi cặp chia hết đều có cầu thang đi xuống không? Gọi hai cạnh là $a$ và $b$, trong đó $a$ không nhỏ hơn $b$, còn $b$ ít nhất bằng $1$. Gọi kết quả là $k$. Đó là một số nguyên, và ta chưa biết nó có phải số chính phương hay không. Làm lại đúng những dòng ở trên, chỉ thay $4$ và $8$ bằng $k$ và $b$, ta được

$$a\cdot(kb-a)=b^2-k.$$

Vậy bạn cặp của $a$ là số $c=kb-a$, và $b$, $c$ là một cặp mới với cùng kết quả $k$. Nhưng nó chỉ là một bậc thang nếu ba điều sau đều ổn.

| Cần kiểm tra | Vì sao đúng |
|---|---|
| $c$ là số nguyên | $c=kb-a$, mà $k$, $b$ và $a$ đều nguyên |
| $c$ không âm | Nếu $c$ bằng $-1$ hoặc nhỏ hơn thì $cb+1$ bằng $0$ hoặc nhỏ hơn. Nhưng $k$ nhân $cb+1$ bằng $c^2+b^2$, và số này lớn hơn $0$ |
| $c$ nhỏ hơn $b$ | $a\cdot c=b^2-k$ nhỏ hơn $b^2$, mà $b^2$ không vượt quá $a\cdot b$ |

![Hình 4. Ba điều cần kiểm tra với 30 và 8. Bạn cặp phải là một trong các số nguyên từ 0 đến 7, và ở đây là số 2.](figs/04-vi.svg)

Vậy từ một cặp ta được một cặp nhỏ hơn, vẫn là những số nguyên từ $0$ trở lên. Nếu $c$ chưa phải là $0$ thì làm lại lần nữa. Mỗi bậc số lại nhỏ đi, mà một dãy số nguyên từ $0$ trở lên thì không thể giảm mãi, như ta đã thấy ở truyện 4.1. Cho nên cầu thang phải dừng.

"Bậc cuối cùng bao giờ cũng có người đứng," bác thủy thủ nói. "Trên tàu của tôi, đó là bác đầu bếp."

Nó chỉ có thể dừng ở $0$, vì từ mọi số khác ta vẫn còn bước xuống được. Mà khi đến $0$, cặp số gồm một số $r$ nào đó và $0$, nên kết quả là $k=r^2$. Cứ cặp nào chia hết thì kết quả là số chính phương.

| Trong danh sách | Cầu thang | Kết quả |
|---|---|---:|
| 27 và 3 | 27; 3; 0 | $3^2$ |
| 64 và 4 | 64; 4; 0 | $4^2$ |
| 30 và 8 | 30; 8; 2; 0 | $2^2$ |
| 112 và 30 | 112; 30; 8; 2; 0 | $2^2$ |

Giờ cũng rõ Oliver đã tìm ra điều gì. Những cặp của cậu là những cặp đứng ngay trên số $0$ một bậc.

Lùi vô hạn là như vậy: từ mỗi trường hợp làm ra một trường hợp nhỏ hơn, cho đến khi các số hết chỗ để lùi. Cách này còn được gọi là phương pháp xuống thang. Cái tên "vô hạn" nghe hơi oan, vì cầu thang không bao giờ vô hạn, và nó có ích chính là nhờ thế. Ta cũng có thể nói theo kiểu của các truyện trước trong chương. Nếu có một số $k$ không phải số chính phương, thì trong mọi cặp cho kết quả $k$ ấy, ta lấy cặp có cánh buồm nhỏ bé nhất. Vậy mà từ cặp bé nhất này, bước thang lại dẫn đến một cặp còn bé hơn.

## Cầu thang không có bậc cuối

Ta đã cần đến số nguyên ở chỗ nào? Thử cho hai cánh buồm có cạnh $6\frac12$ và $\frac12$ gang. Số vải là $42\frac14+\frac14=42\frac12$ ô, còn chiếc võng kèm miếng vá là $3\frac14+1=4\frac14$ ô. Kết quả đúng bằng $10$. Chia hết hẳn hoi, mà $10$ không phải số chính phương.

Bạn cặp của $6\frac12$ là $10\cdot\frac12-6\frac12=-1\frac12$. Bước này rơi xuống dưới $0$, tức là điều thứ hai trong bảng đã hỏng. Lý do ghi ở đó chỉ dành cho số nguyên, vì với số nguyên thì ngay dưới $0$ là $-1$. Còn ở đây $c\cdot b$ chỉ là $-\frac34$, cộng thêm $1$ thì vẫn dương. Mà dù một cầu thang phân số có ở yên phía trên $0$ thì cũng chưa chắc nó dừng. Ta có thể đi từ $1$ xuống $\frac12$, xuống $\frac14$, xuống $\frac18$, và lúc nào cũng còn một bậc nữa.

![Hình 5. Bên trái, các bậc là số nguyên nên cầu thang phải dừng. Bên phải, bậc sau cao bằng nửa bậc trước, và không có bậc cuối cùng.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Giữ hai trong ba số, tìm bạn cặp, kiểm tra ba điều, rồi đọc kết quả ở bậc cuối.](figs/06-vi.svg)

Dấu hiệu để nghĩ đến cách này là một câu hỏi về số nguyên, trong đó từ một nghiệm ta làm ra được một nghiệm khác cùng loại. Nếu nghiệm mới nhỏ hơn, ta cứ đi xuống đến nghiệm nhỏ nhất, vì ở đó chẳng còn mấy thứ phải kiểm tra.

Bốn chiếc võng sẽ treo ở bức tường phía sau cột buồm, nơi có ba móc đỏ và ba móc xanh. Oliver căng dây từ mỗi móc đỏ sang một móc xanh để xem treo thế nào cho đẹp, và hai sợi dây cắt nhau. Với những người muốn ngủ thì như vậy không ổn. Chỉ có sáu cách nối ba móc đỏ với ba móc xanh. Liệu có phải lúc nào cũng có một cách không sợi nào cắt sợi nào, và có tìm được cách ấy mà không phải thử cả sáu không?

## Bí mật toán học

> **Điều cần chứng minh.** Cho $a$ và $b$ là hai số nguyên, mỗi số ít nhất bằng $1$. Nếu
>
> $$k=\frac{a^2+b^2}{ab+1}$$
>
> là số nguyên thì $k$ là số chính phương.
>
> **Bước thang.** Giả sử $a\ge b$. Bạn cặp $c=kb-a$ là số nguyên với $0\le c<b$, và cặp $b$, $c$ cho cùng một số $k$.
>
> **Bậc cuối.** Các số không thể giảm mãi. Vậy ta đến một cặp $r$, $0$, và ở đó $k=r^2$.
>
> **Phương pháp lùi vô hạn.** Nếu từ mỗi nghiệm gồm những số nguyên từ $0$ trở lên đều có một nghiệm cùng loại nhỏ hơn, thì không có nghiệm nào cả. Nếu chỉ bước xuống được khi còn ở phía trên $0$, thì nghiệm nào cũng dẫn xuống $0$.

Cách đọc các ký hiệu: $k$ là số bộ võng cắt được. Nói $a$ và $c$ là bạn cặp nghĩa là tổng của chúng bằng $kb$ và tích của chúng bằng $b^2-k$. Cả hai đều hợp với $b$, vì $x\cdot(kb-x)$ không thay đổi khi $x$ và $kb-x$ đổi chỗ cho nhau.

## Sổ tay của Alice

| Việc tôi làm | Với hai cánh buồm | Cẩn thận |
|---|---|---|
| Giữ lại vài số và hỏi về số còn lại | Giữ 4 và 8, cho 30 thay đổi | Hỏi mọi nghiệm, đừng chỉ hỏi nghiệm đã biết |
| Tìm bạn cặp | Tổng là 32, tích là 60 | Phải cùng loại: nguyên và không âm |
| Chứng tỏ nó nhỏ hơn | $c<b$ | Với phân số thì nhỏ hơn vẫn chưa đủ |
| Đi xuống đến cùng | Ở số 0 thì đọc được số chính phương | Phải nói vì sao không dừng sớm hơn |

## Thử nghĩ xem

1. Hai cánh buồm có cạnh $240$ và $27$ gang cũng chia hết. Chúng cho mấy chiếc võng, và cầu thang gồm những số nào?
2. Hãy dùng cầu thang để đi lên: sau $0$; $2$; $8$; $30$; $112$ là số nào? Quy tắc nào cho ra số ấy?
3. Giả sử $\sqrt2$ bằng một phân số $\frac ab$ với $a$, $b$ nguyên, và ta lấy phân số có $b$ nhỏ nhất. Hãy kiểm tra rằng $\frac{2b-a}{a-b}$ cũng sẽ bằng $\sqrt2$. Vì sao điều này mâu thuẫn?

::: {.answers}
**Lời giải.** 1. Số ô vải là $57\,600+729=58\,329$, và $240\cdot27+1=6481$. Kết quả là $9$. Bạn cặp của $240$ là $9\cdot27-240=3$, bạn cặp của $27$ là $9\cdot3-27=0$. Cầu thang là $240$; $27$; $3$; $0$, và $9=3^2$. 2. Tổng của hai bạn cặp bằng $4$ lần số đứng giữa chúng. Vậy số tiếp theo là $4\cdot112-30=418$. 3. Ta có $a^2=2b^2$. Khi đó $(2b-a)^2=4b^2-4ab+a^2=6b^2-4ab$, và $2(a-b)^2=2a^2-4ab+2b^2$ cũng bằng $6b^2-4ab$. Vậy bình phương của phân số mới là $2$, và phân số ấy dương, vì $a$ nằm giữa $b$ và $2b$. Cũng vì thế $a-b$ là một số nguyên lớn hơn $0$ và nhỏ hơn $b$. Như vậy lại có một mẫu số nhỏ hơn mẫu số nhỏ nhất.
:::

## Ghi chú lịch sử

**Một bài toán ở Canberra.** Câu hỏi về những chiếc võng là bài thứ sáu của kỳ thi Olympic Toán học Quốc tế năm 1988, tổ chức ở Canberra. Trong đề bài không có mảnh vải nào: cho $a$ và $b$ là hai số nguyên dương sao cho $ab+1$ là ước của $a^2+b^2$, hãy chứng minh rằng $\frac{a^2+b^2}{ab+1}$ là bình phương của một số nguyên. Đó là bài cuối cùng của ngày thi thứ hai. Hai chữ "nguyên" và "dương" trong đề chính là hai điều mà các bước kiểm tra của cầu thang cần đến.

*Nguồn: Olympic Toán học Quốc tế lần thứ 29, Canberra 1988, đề thi ngày thứ hai, imo-official.org, mở ngày 1 tháng 1 năm 2027.*

**Cầu thang bỏ dở của Fermat.** Năm 1659, Pierre de Fermat nhờ Pierre de Carcavi chuyển cho Christiaan Huygens một bản kể về những khám phá của mình trong số học. Ông mô tả ở đó phương pháp lùi vô hạn. Ví dụ của ông là: mỗi số nguyên tố lớn hơn một bội của $4$ đúng một đơn vị đều là tổng của hai số chính phương. Nếu có một số nguyên tố như thế mà không phải, ông viết, thì sẽ có một số nhỏ hơn cũng không phải, rồi cứ thế mãi. Ông không nói làm sao tìm ra số nhỏ hơn. Về sau Leonhard Euler mới bổ sung những bước còn thiếu. Bảo rằng có cầu thang thì dễ. Còn phải chỉ ra được bước thang nữa.

*Nguồn: J. J. O'Connor và E. F. Robertson, MacTutor History of Mathematics, "Pierre de Fermat", mở ngày 1 tháng 1 năm 2027.*
