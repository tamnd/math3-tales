---
title: Ba cộng hai, có lý do hẳn hoi
form: 2
quote: "Tôi đi từ nhà số ba thêm hai cửa, rồi từ nhà số hai thêm ba cửa, lần nào cũng gặp đúng con chó ấy."
by: "Bác đưa thư của con phố mới"
---

Túi trái của Oliver có ba cái đinh, túi phải có hai cái, và sáng thứ Ba cậu đem nộp cả vào kho của bà đốc công. Trên phiếu cậu ghi $3+2$. Bà nhận đinh rồi trả lại phiếu. Số 3 thì hợp lệ, số 2 cũng vậy, vì cả hai đã được dựng từ một chiếc hộp rỗng hôm thứ Hai. Nhưng giữa chúng có một dấu chữ thập nhỏ mà chưa ai giao tới.

Vậy là trên bãi đất này có số mà chưa có phép cộng. Trong tay mọi người chỉ có con phố hôm thứ Hai: một nhà đầu, là nhà số $0$, và từ mỗi nhà một mũi tên sang nhà kế tiếp. Đi kèm là ba quy tắc. Không có hai nhà nào chung nhà kế tiếp, nhà số $0$ không phải là nhà kế tiếp của nhà nào, và ngoài những nhà đi từng bước từ nhà số $0$ mà tới thì không còn nhà nào khác.

Oliver thọc tay vào hai cái túi rỗng. Phải dặn con phố thế nào để nó biết cộng?

## Phép cộng trong hai dòng

Cô bé Alice viết $s(3)$ để chỉ nhà kế tiếp của nhà số $3$, nên $s(3)=4$. Rồi cô nhớ đến chuyện bánh mì hôm thứ Hai. Cả một con phố vô tận đã được chia bánh chỉ bằng hai dòng, một dòng cho nhà số $0$ và một dòng cho "nhà kế tiếp". Biết đâu phép cộng cũng làm được như vậy. Cộng $2$ vào $3$ là bắt đầu ở nhà số $3$ rồi đi hai bước. Vậy cô cần một dòng cho trường hợp không bước bước nào, và một dòng cho trường hợp bước thêm một bước:

$$\begin{aligned}m+0&=m\\ m+s(n)&=s(m+n)\end{aligned}$$

Dòng thứ nhất nói: ai không bước thì ở nguyên chỗ cũ. Dòng thứ hai nói: muốn đi nhiều hơn $n$ bước một bước, hãy đi $n$ bước, rồi đi thêm một bước. Đây là những gì hai dòng ấy làm với tờ phiếu của Oliver, và với chính tờ phiếu ấy đọc ngược lại.

| Ba cộng hai | Hai cộng ba |
|---|---|
| $3+0=3$ | $2+0=2$ |
| $3+1=s(3+0)=s(3)=4$ | $2+1=s(2+0)=s(2)=3$ |
| $3+2=s(3+1)=s(4)=5$ | $2+2=s(2+1)=s(3)=4$ |
| | $2+3=s(2+2)=s(4)=5$ |

![Hình 1. Hai chuyến đi bộ. Chỗ bắt đầu khác nhau, độ dài khác nhau, mà dừng ở cùng một cửa.](figs/01-vi.svg)

Số $5$ đây rồi, và bước nào đi tới nó cũng có lý do. Cứ như thế, hai dòng ấy điền đầy cả một bảng cộng. Cột đầu tiên có ngay nhờ dòng thứ nhất, còn mỗi ô khác là số kế tiếp của ô bên trái nó.

![Hình 2. Bảng cộng. Cột dưới số 0 là do dòng thứ nhất. Mỗi mũi tên là một lần dùng dòng thứ hai.](figs/02-vi.svg)

## Oliver đã kiểm tra rồi

Oliver hài lòng vì $3+2$ và $2+3$ ra cùng một số. Cậu biết điều này từ năm lên bốn, và giờ thì cậu đã kiểm tra. Cậu nhìn vào bảng, kiểm tra thêm chín cặp nữa. Với cậu thế là xong: trong phép cộng, thứ tự không quan trọng.

Bà đốc công hỏi cậu đọc điều ấy ở đâu. Hai chuyến đi trong Hình 1 là hai chuyến khác nhau. Một chuyến bắt đầu ở nhà $3$ và ngắn, chuyến kia bắt đầu ở nhà $2$ và dài. Cái bảng cho thấy chúng gặp nhau ở một vài cặp. Về $58+71$ thì bảng không nói gì, và có những cặp số mà sẽ chẳng bao giờ có ai thử.

Giáo sư Abel ngồi trên một cái xô úp ngược, nãy giờ vẫn nghe. Ông không phản đối câu nào. Ông chỉ nhờ Alice sửa một chữ trong dòng thứ hai: *mỗi khi bước thêm một bước thì đi qua **hai** cửa.* Cô vẽ một vòng tròn nhỏ làm dấu cho phép tính mới này:

$$\begin{aligned}m\circ0&=m\\ m\circ s(n)&=s(s(m\circ n))\end{aligned}$$

Hai dòng này cũng tử tế như hai dòng cũ. Cặp số nào cũng nhận được một kết quả. Và bây giờ, hãy nhìn lại tờ phiếu của Oliver.

![Hình 3. Quy tắc bước đôi. Từ nhà 3, hai bước đôi dẫn tới nhà 7. Từ nhà 2, ba bước đôi dẫn tới nhà 8.](figs/03-vi.svg)

| | Với dấu cộng | Với vòng tròn nhỏ |
|---|---:|---:|
| 3 rồi 2 | $3+2=5$ | $3\circ2=3+2+2=7$ |
| 2 rồi 3 | $2+3=5$ | $2\circ3=2+2+2+2=8$ |

Vậy một phép tính làm bằng hai dòng hoàn toàn có thể kén thứ tự. Nếu phép cộng không kén, thì phải có lý do, và lý do phải nằm trong chính hai dòng của nó.

## Ba ngọn đèn

Họ đi tìm lý do bằng những ngọn đèn của Chương 7. Muốn chỉ ra một điều cho mọi số $n$, ta chỉ ra nó cho số $0$, rồi chỉ ra rằng số nào cũng truyền được nó cho số kế tiếp. Lần này cần ba ngọn đèn, thắp lần lượt.

**Ngọn đèn thứ nhất: $0+n=n$.** Trông thì giống dòng thứ nhất của bản thiết kế, nhưng không phải. Dòng thứ nhất có số $0$ ở bên phải: không bước, nên ở nguyên chỗ cũ. Ở đây số $0$ nằm bên trái: ta bắt đầu ở nhà đầu phố và đi $n$ bước. Với $n=0$ thì điều này có sẵn, vì $0+0=0$ theo dòng thứ nhất. Và nếu $0+4=4$ thì $0+5=s(0+4)=s(4)=5$. Với số $n$ nào cũng nói được y như vậy: nếu $0+n=n$ thì

$$0+s(n)=s(0+n)=s(n).$$

![Hình 4. Những ngọn đèn của 0 + n = n. Ngọn đầu cháy nhờ dòng thứ nhất, và mỗi ngọn thắp ngọn kế tiếp nhờ dòng thứ hai.](figs/04-vi.svg)

**Ngọn đèn thứ hai: $s(m)+n=s(m+n)$.** Ai bắt đầu xa hơn một nhà thì đến nơi cũng xa hơn một nhà. Hãy so sánh hai hàng của bảng cộng:

| $n$ | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| $3+n$ | 3 | 4 | 5 | 6 |
| $4+n$ | 4 | 5 | 6 | 7 |

Ở chỗ $n=0$, hàng dưới hơn hàng trên một nhà, vì nó bắt đầu xa hơn một nhà. Mỗi bước, cả hai hàng cùng đi thêm một nhà, nên hàng dưới vẫn hơn một nhà. Chứng minh chỉ có vậy.

**Ngọn đèn thứ ba: $m+n=n+m$.** Trước hết lấy $m=3$. Với $n=0$, ta cần $3+0=0+3$. Vế trái là $3$ theo bản thiết kế, vế phải là $3$ nhờ ngọn đèn thứ nhất. Bây giờ giả sử ngọn đèn của số $n$ đang cháy, tức là $3+n=n+3$. Khi đó

$$3+s(n)=s(3+n)=s(n+3)=s(n)+3.$$

Dấu bằng đầu là dòng thứ hai của bản thiết kế. Dấu bằng ở giữa là ngọn đèn của $n$. Dấu bằng cuối là ngọn đèn thứ hai. Vậy ngọn đèn của $s(n)$ cũng cháy. Không chỗ nào cần đến con số $3$, và với số $m$ nào thì mấy dòng này cũng dùng được.

Còn những bước đôi thì sao? Ở đó ngọn đèn thứ nhất tắt ngay từ bước đầu: theo hai dòng mới, $0\circ1=s(s(0\circ0))=s(s(0))=2$, chứ không phải $1$. Một chứng minh tự chỉ ra chỗ nào nó cần đến bản thiết kế thật, còn chín cặp số của Oliver thì không chỉ ra được.

## Đổi chỗ để làm gì

Bác đưa thư của con phố mới cần tính $2+97$. Oliver xin đi bộ giúp bác. Cậu xuất phát từ nhà số $2$. Alice chờ một lát, nhìn tờ phiếu, xoay ngược nó lại, rồi xuất phát từ nhà số $97$.

::: {.verse}
**Hai lối đến nhà chín mươi chín**

| Cậu đi từ cửa số hai,
| Chín mươi bảy bước còn dài lắm thay.
| Đến nhà mười một, mỏi giày,
| Cậu ngồi nghỉ, chẳng buồn xoay xở gì.
|
| Cô quay ngược phiếu rồi đi,
| Chín mươi bảy ấy, bước thì có hai.
| Cậu nghe cô gọi thật dài:
| "Tớ đang ở cửa, đợi ai đây mà!"
|
| Tổng nào cũng có hai nhà
| Để mình xuất phát, chọn ra nhà nào.
| Khôn thì nhìn trước xem sao,
| Từ nhà số lớn mà vào cho mau.
:::

Đứa trẻ nào biết đếm tiếp từ số lớn hơn cũng đang dùng ngọn đèn thứ ba. Làm thế được là vì điều ấy đã được chứng minh cho mọi cặp số, kể cả cặp $2$ và $97$.

Buổi chiều, kho của bà đốc công có thêm hai món, cả hai đều làm từ phép cộng. **Phép nhân** cũng có hai dòng: $m\cdot0=0$, và $m\cdot s(n)=m\cdot n+m$. Vậy $2\cdot3$ là ba chuyến đi, mỗi chuyến hai bước, nối đuôi nhau từ nhà số $0$.

![Hình 5. Hai nhân ba: ba chuyến đi, mỗi chuyến hai bước, bắt đầu từ nhà 0. Các số dưới phố là 2 nhân 1, 2 nhân 2 và 2 nhân 3.](figs/05-vi.svg)

Còn **không vượt quá** thì chẳng cần dòng nào. Ta viết $m\le n$ nếu có một chuyến đi dẫn từ $m$ tới $n$, nghĩa là $n=m+k$ với một số $k$ nào đó. Vậy $3\le5$, vì $5=3+2$. Và $3\le3$, vì chuyến đi được phép không có bước nào. Phép nhân cũng không kén thứ tự, và điều này cũng chứng minh được bằng những ngọn đèn. Cuốn cẩm nang làm việc đó ở Mục 11.2, còn ở đây ta tạm tin.

## Con đường đã đi

![Hình 6. Cái gì nằm trên cái gì. Việc đổi chỗ nằm trên hai ngọn đèn nhỏ hơn, và chúng nằm trên hai dòng của phép cộng.](figs/06-vi.svg)

Oliver nhận lại tờ phiếu, lần này có đóng dấu. Cậu vẫn nghĩ về những chuyến đi. Đi tới thì từ nhà nào cũng đi được xa bao nhiêu tùy ý. Cậu đứng ở nhà số $2$ và thử lùi năm bước. Lùi được hai bước, cậu đứng ở nhà số $0$, một chân giơ giữa không trung.

Sau lưng cậu, chú mèo Euclid đang ngồi trước tiệm cá. Trên đĩa của chú có hai con cá. Trên cửa treo tờ giấy ghi rằng chú còn nợ năm con. Một chú mèo như thế thì ở nhà số mấy?

## Bí mật toán học

> Trong một hệ Peano, phép cộng và phép nhân được định nghĩa bằng đệ quy. Với mọi $m$ và $n$ thuộc $\mathbb N$:
>
> $m+0=m$ và $m+s(n)=s(m+n)$,
>
> $m\cdot0=0$ và $m\cdot s(n)=m\cdot n+m$.
>
> **Bổ đề.** $0+n=n$ và $s(m)+n=s(m+n)$.
>
> **Định lý** (tính chất giao hoán)**.** $m+n=n+m$.
>
> **Thứ tự.** $m\le n$ nghĩa là $n=m+k$ với một số $k$ nào đó thuộc $\mathbb N$.
>
> **Giản ước.** Nếu $k+m=k+n$ thì $m=n$.

Cách đọc các ký hiệu: trong một định nghĩa đệ quy, dòng đầu nói về $0$, dòng sau nói về số liền sau. Với $n=0$, dòng sau cho $m+1=s(m+0)=s(m)$, nên từ nay "số liền sau" và "cộng một" là một.

Giản ước được chứng minh bằng ngọn đèn theo $k$. Với $k=0$, ta cần: nếu $0+m=0+n$ thì $m=n$, và đó chính là ngọn đèn thứ nhất. Từ $k$ sang $s(k)$, ngọn đèn thứ hai biến $s(k)+m=s(k)+n$ thành $s(k+m)=s(k+n)$. Không có hai nhà nào chung nhà kế tiếp, nên $k+m=k+n$, và ngọn đèn của $k$ cho $m=n$. Ta sẽ cần điều này ở truyện 11.3.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phép cộng trong hai dòng | Đi $n$ bước từ nhà $m$ | Dựng phép cộng từ "kế tiếp" |
| Bảng cộng | Mỗi ô là số kế tiếp của ô bên trái | Điền dần từng tổng |
| Bước đôi | Một đầu là 7, đầu kia là 8 | Thấy rằng có phép tính kén thứ tự |
| Số 0 ở bên trái | Chuyến đi từ nhà đầu phố | Ngọn đèn thứ nhất của chứng minh |
| Đổi chỗ | Hai chuyến đi, một cánh cửa | Chọn chuyến ngắn hơn |
| Phép nhân và "không vượt quá" | Những chuyến đi nối đuôi nhau | Dựng thêm mà không cần vật liệu mới |

## Thử nghĩ xem

1. Chỉ dùng hai dòng của phép cộng, hãy chỉ ra rằng $2+2=4$. Mỗi dòng được dùng mấy lần?
2. Một quy tắc mới có hai dòng $m\star0=0$ và $m\star s(n)=s(m\star n)$. $3\star2$ và $2\star3$ là bao nhiêu?
3. Bạn muốn dùng những ngọn đèn để chỉ ra rằng $0\cdot n=0$ với mọi $n$. Trường hợp $n=0$ là gì, và bước tiếp theo nói gì?

::: {.answers}
**Lời giải.** 1. $2+2=s(2+1)$, $2+1=s(2+0)$ và $2+0=2$. Vậy $2+2=s(s(2))=s(3)=4$. Dòng thứ hai được dùng hai lần, dòng thứ nhất một lần. 2. Kết quả luôn là số thứ hai, vì chuyến đi bắt đầu ở $0$ và có $n$ bước. Vậy $3\star2=2$ và $2\star3=3$, và quy tắc này kén thứ tự. 3. Trường hợp $n=0$ là $0\cdot0=0$, dòng đầu của phép nhân. Bước tiếp theo nói: nếu $0\cdot n=0$ thì $0\cdot s(n)=0\cdot n+0=0+0=0$.
:::

## Ghi chú lịch sử

**Một cuốn sách không có hai nhân hai.** Năm 1930, Edmund Landau xuất bản *Grundlagen der Analysis*, cuốn sách dựng các con số từ những quy tắc của Peano qua 301 định lý có đánh số. Trong lời tựa, ông nói rằng bảng cửu chương không có mặt trong sách, đến cả $2\cdot2=4$ cũng không, nhưng ông khuyên bạn đọc làm nó như một bài tập. Ông còn kể một tai nạn với phép cộng. Người trợ lý của ông là Grandjot giảng bài theo bản ghi của Landau, rồi đem trả lại kèm một lời phản đối: tổng $x+y$ chưa được định nghĩa tử tế. Grandjot nói phải. Vì sao được phép định nghĩa một tổng bằng hai dòng, điều đó cần một chứng minh riêng. Đến phút chót, tiến sĩ Kalmár ở Szeged đưa ra một chứng minh ngắn.

*Nguồn: E. Landau, các lời tựa của "Foundations of Analysis" (1930, bản tiếng Anh 1951), MacTutor History of Mathematics, Đại học St Andrews.*
