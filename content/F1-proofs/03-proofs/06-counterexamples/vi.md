---
title: Bốn mươi tấm ván tốt
form: 2
quote: "Ô của tôi chưa dột giọt nào. Tôi chỉ mang nó đi khi trời xanh."
by: "Người gác hẻm núi"
---

Để khánh thành tấm ván số $40$, Oliver đã vẽ một tấm biểu ngữ và soạn một bài diễn văn. Bài diễn văn nói về lòng tin. Nó dài từ tấm số $0$ đến tấm số $39$, vì cậu vừa đi vừa đọc, và đến câu "và như thế, thưa các bạn, mãi mãi" thì cậu đặt chân lên tấm tiếp theo.

Trên mỗi tấm ván ở đây đều khắc nung cùng một câu, chỉ khác con số. Trên tấm số $n$ ghi: *$n^2+n+41$ là số nguyên tố.* Vậy tấm số $0$ nói rằng $41$ là số nguyên tố, còn tấm số $1$ nói rằng $43$ là số nguyên tố. **Số nguyên tố** là số tự nhiên lớn hơn $1$ chỉ chia hết cho $1$ và cho chính nó. Có người đã thử bốn mươi câu đầu tiên, và câu nào cũng đúng.

Trước bài diễn văn, Alice đã buộc một sợi dây quanh người Oliver. Giờ thì cậu treo lủng lẳng bên dưới mặt cầu, quay chầm chậm, tay vẫn không rời tấm biểu ngữ. BỐN MƯƠI TẤM VÁN TỐT, biểu ngữ viết, CÁC TẤM SAU CŨNG TỐT.

Tấm số $40$ bị làm sao vậy?

::: {.verse}
**Lễ khánh thành**

| Tấm số không rất chắc,
| Tấm số một cũng bền,
| Ba mươi chín vẫn tốt,
| Cậu giơ biểu ngữ lên.
|
| "Bốn mươi tấm đều vững,
| Tấm sau ắt vững theo!"
| Tấm sau không nghe thấy,
| Mở ra, cậu rơi vèo.
:::

![Hình 1. Các tấm ván đến số 39 đều chịu được. Tấm số 40 thì không, mà nó cũng được khen trong cùng bài diễn văn.](figs/01-vi.svg)

## Một chọi bốn mươi

Trong lúc cậu được kéo lên, Alice tính xem điều ghi trên tấm ván ra bao nhiêu.

$$40^2+40+41=40\cdot40+40+41=40\cdot41+41=41\cdot41.$$

Số ấy là $1681=41\cdot41$, và nó chia hết cho $41$. Nó không phải là số nguyên tố. Câu trên tấm ván sai, mà ở nơi này một câu sai thì không đỡ được ai.

| $n$ | $n^2+n+41$ | Nguyên tố? |
|---:|---:|---|
| 0 | 41 | có |
| 1 | 43 | có |
| 2 | 47 | có |
| 10 | 151 | có |
| 20 | 461 | có |
| 39 | 1601 | có |
| 40 | $1681=41\cdot41$ | không |

![Hình 2. Bốn mươi hàng, mỗi hàng bốn mươi tấm lát, thêm một cột 40 tấm và một hàng 41 tấm. Gộp lại thành hình vuông 41 nhân 41.](figs/02-vi.svg)

Oliver đã đứng lại trên mặt cầu và khá hãnh diện về sợi dây của mình. Bốn mươi chọi một, cậu nói. Bỏ phiếu ở đâu thì như thế cũng là thắng, và một ngoại lệ chỉ cho thấy quy tắc ấy tốt đến mức nào.

Cậu nói thế là phải, nếu mảnh giấy ghi "phần lớn". Nhưng mảnh giấy ghi rằng *mọi* tấm ván đều tốt, tức là nói về từng tấm một, không chừa tấm nào. Chỉ cần gặp một tấm không đúng là câu ấy đổ, mà đã đổ là đổ hẳn, dù quanh cái lỗ có bao nhiêu tấm ván tốt đi nữa. Thứ như vậy gọi là **phản ví dụ**. Muốn chứng minh một điều về mọi số thì cần một chứng minh. Muốn bác bỏ nó thì chỉ cần một con số, và lòng kiên nhẫn để đi tìm.

Đó là mặt dễ chịu của chữ "mọi". Ở 3.4 ta đã phải vất vả lắm mới chứng tỏ được rằng một điều *không bao giờ* xảy ra. Ở đây chỉ một phép tính là đủ.

## Ai được làm phản ví dụ?

Oliver thích ngay. Giờ cậu muốn tự tay bác bỏ một câu. Trên tấm ván bên cạnh cậu đọc thấy: *Nếu một số lẻ và lớn hơn $1$ thì nó là số nguyên tố.* Sai rồi, cậu kêu lên, cứ nhìn số $4$ mà xem!

Nhưng số $4$ chẳng liên quan gì. Tấm ván hứa một điều cho các số lẻ, mà $4$ thì không lẻ. Tấm ván không nói gì về nó cả. Ta đã biết điều này từ Chương 1: "nếu P thì Q" chỉ sai trong đúng một trường hợp, khi P đúng mà Q sai.

| Số | Lẻ? | Nguyên tố? | Nó làm gì với lời hứa |
|---:|---|---|---|
| 7 | có | có | giữ lời hứa |
| 4 | không | không | không được hứa gì |
| 2 | không | có | không được hứa gì |
| 9 | có | không | phá lời hứa |

Một phản ví dụ phải làm hai việc. Nó phải **thỏa phần "nếu" mà hỏng phần "thì"**. Số $9$ lẻ và lớn hơn $1$, mà $9=3\cdot3$. Thế là hết đời tấm ván, và Oliver đã tự mình tìm ra số ấy.

![Hình 3. Bốn căn phòng cho bốn con số. Chỉ có một phòng là nguy hiểm cho lời hứa.](figs/03-vi.svg)

## Chứng minh ở mặt sau

Rồi Alice lật mảnh giấy lại, và ở mặt sau có một chứng minh.

> Cho $n$ là số tự nhiên và $N=n(n+1)+41$. Theo 3.5, phần đầu chẵn, còn $41$ lẻ. Vậy $N$ lẻ, và $N$ không chia hết cho $2$. Giờ chia cho $3$. Phần $n(n+1)$ có số dư $0$ hoặc $2$, còn $41$ có số dư $2$. Cộng lại được $2$ hoặc $4$. Vậy $N$ có số dư $2$ hoặc $1$, và $N$ không chia hết cho $3$. Cũng bằng cách ấy ta thấy $N$ không bao giờ chia hết cho $5$, $7$, $11$ và các số nguyên tố khác cho đến $37$. Vậy ngoài chính $N$ ra, không số nguyên tố nào là ước của $N$. Do đó $N$ là số nguyên tố.

Làm công phu đến thế, mà điều cần chứng minh lại sai. Vậy phải có một câu sai. Tấm số $40$ cho ta biết là câu nào. Ở đó $N=1681$, và ước nguyên tố của nó là $41$.

Bạn hãy đọc chậm cho đến số $37$. Đến đó thì mọi câu đều đúng. Lấy $n=4$ làm ví dụ: $4\cdot5=20$ có số dư $2$, $41$ có số dư $2$, cộng lại được $4$, mà $4$ có số dư $1$. Đúng là $61$ có số dư $1$. Nói chung, bản thân $n$ có số dư $0$, $1$ hoặc $2$, khi đó $n(n+1)$ có cùng số dư với $0\cdot1=0$, $1\cdot2=2$ hoặc $2\cdot3=6$, tức là $0$, $2$ hoặc $0$. Với $5$ phải thử năm số dư, với $37$ phải thử ba mươi bảy, và một máy tính đã đi qua hết các trường hợp ấy cho cuốn sách này. Câu hỏng là câu liền sau: "Vậy ngoài chính $N$ ra, không số nguyên tố nào là ước của $N$". Các số nguyên tố *cho đến $37$* không phải là ước của $N$. Còn về $41$ thì chưa ai nói một lời. Đó lại là lỗi cũ ở ngã rẽ: bỏ sót một trường hợp.

Phản ví dụ không chỉ để bác bỏ. Nó đi suốt chứng minh rồi dừng lại ở đúng câu không nằm trên cái gì.

Phần còn lại của chứng minh thì cứu được, nếu ta chỉ hỏi về những số $N$ nhỏ hơn $1681$. Giả sử một số $N$ như thế không phải là số nguyên tố.

| Bước | Ta được gì | Nằm trên cái gì |
|---|---|---|
| 1 | $N=ab$, với $a$ và $b$ lớn hơn $1$ | $N$ không phải là số nguyên tố |
| 2 | một trong hai số ấy nhỏ hơn $41$ | nếu không thì $N\ge41\cdot41=1681$ |
| 3 | số ấy có một ước nguyên tố không quá $37$ | tạm tin cho đến Chương 9 |
| 4 | ước nguyên tố ấy cũng là ước của $N$ | bước 1 |
| 5 | vô lý | không số nguyên tố nào đến $37$ là ước của $N$ |

Do đó mọi $N$ nhỏ hơn $1681$ đều là số nguyên tố. Với $n=39$ ta có $1601$, vẫn còn nhỏ hơn. Với $n=40$ ta có chính $1681$.

Bốn mươi tấm ván tốt không phải là do may. Chúng *phải* tốt, và giờ ta đã biết lý do. Lý do ấy dừng ở tấm số $39$, còn về những tấm sau thì nó không nói gì cả. Tấm số $40$ hỏng, tấm số $41$ cũng hỏng, nhưng tấm số $42$ lại tốt, vì $1847$ là số nguyên tố. Bác Ponver cạo sạch mảnh giấy rồi viết lên đó câu đúng: *với mỗi $n$ từ $0$ đến $39$, $n^2+n+41$ là số nguyên tố.*

![Hình 4. Giá trị ở từng tấm ván. Dưới vạch 41 nhân 41, số nào không nguyên tố thì phải có một ước nhỏ, mà ước nhỏ thì không có.](figs/04-vi.svg)

## Tìm ở đâu?

Phản ví dụ không nhất thiết phải lớn hay kỳ quặc. Phần nhiều chúng ở ngay gần cửa, chỗ người ta đi qua mà không nhìn. Đây là danh sách nghi phạm của Alice:

| Nghi phạm | Một điều người ta hay nói | Chuyện xảy ra |
|---|---|---|
| số $0$ | Hai lần một số tự nhiên thì lớn hơn số ấy | $2\cdot0=0$ |
| số âm | Tổng thì lớn hơn số hạng đầu | $5+(-3)=2$ |
| phân số dương nhỏ hơn $1$ | $x^2$ ít nhất bằng $x$ | $\left(\tfrac12\right)^2=\tfrac14$ |
| hai thứ khác loại | Nếu $mn$ chẵn thì cả $m$ và $n$ đều chẵn | $2\cdot3=6$ |
| hai số quen mặt | $\sqrt{a^2+b^2}=a+b$ | $\sqrt{3^2+4^2}=5$, không phải $7$ |

Lại còn phải nhìn những con số được viết ngay trong câu. Trong $n^2+n+41$ có số $41$, và với $n=41$ thì cả ba phần đều là bội của nó: $41\cdot41+41+41=41\cdot43$. Ai thay số $41$ vào trước tiên thì không cần đến dây.

![Hình 5. Các nghi phạm trên trục số. Trong mỗi ô là điều câu nói khẳng định về chúng, và điều ấy sai.](figs/05-vi.svg)

Nếu tìm rất lâu mà không thấy gì thì ta biết được điều gì? Không nhiều. Có thể câu ấy đúng, và đã đến lúc đi tìm chứng minh. Việc tìm phản ví dụ thường cũng giúp cho chuyện đó, vì ta bắt đầu thấy *tại sao* không gì làm câu ấy đổ được.

Nhưng có một loại câu không dễ bác bỏ như vậy. Câu "có một phân số mà bình phương bằng $2$" không đổ chỉ vì $\tfrac75$ không vừa. Ở đây phải chứng tỏ rằng phân số *nào* cũng không vừa, và đó chính là phần việc nặng nhọc ở 3.4.

| Câu nói rằng | Muốn chứng minh | Muốn bác bỏ |
|---|---|---|
| với mọi thứ | một chứng minh dùng được cho từng thứ | một phản ví dụ |
| tồn tại một thứ | một vật chứng | một chứng minh rằng không thứ nào được |

## Con đường đã đi

![Hình 6. Câu "không phải với mọi" chỉ nằm trên một tấm ván. Bên phải, câu nhỏ hơn nằm trên hai lý do.](figs/06-vi.svg)

Tấm biểu ngữ đẹp quá, vứt đi thì tiếc. Alice cắt bỏ nửa sau, và BỐN MƯƠI TẤM VÁN TỐT giờ được treo ngay trước tấm số $40$. Bên dưới, giáo sư Abel viết điều ông nghĩ về chữ "mọi":

::: {.verse}
**Một chữ nặng**

| Nói "mọi chim hót" thì oai,
| Thế là chẳng được sót ai trong rừng.
| Một con im tiếng, xin đừng
| Bảo rằng tất cả tưng bừng hót ca.
| Nghe bao nhiêu, hãy nói ra:
| "Bốn mươi con hót", thế là đủ hay.
:::

Phía sau tấm số $40$, bác Ponver đã lát những tấm khác, khắc những câu tử tế hơn, và chúng dẫn sang bờ bên kia. Ở đó có trạm thu phí. Trạm có một ô cửa nhỏ có song sắt, và sau song sắt là một người thư ký chuyên đọc chứng minh. Oliver muốn nộp chứng minh hay nhất mà hai bạn có, cái chứng minh của ngày thứ ba về bình phương chẵn. Ai cũng đã kiểm tra nó. Bao nhiêu cặp mắt không thấy gì sai, vậy một người thư ký còn tìm được cái gì?

## Bí mật toán học

> **Phản ví dụ.** Mệnh đề "với mọi $x$, $P(x)$" sai ngay khi có một $x$ làm cho $P(x)$ sai. Với mệnh đề "với mọi $x$, nếu $P(x)$ thì $Q(x)$", phản ví dụ là một $x$ có $P(x)$ đúng và $Q(x)$ sai.
>
> **Định lý.** Mệnh đề "với mọi số tự nhiên $n$, $n^2+n+41$ là số nguyên tố" sai. Một phản ví dụ là $n=40$.

Cách đọc: $P(x)$ là cách viết ngắn cho một câu nói về $x$, ví dụ "$x$ lẻ", còn $Q(x)$ là một câu khác, ví dụ "$x$ là số nguyên tố". Câu đầu là quy tắc phủ định của Chương 2. Phủ định của "với mọi $x$, $P(x)$" là "tồn tại $x$ mà không $P(x)$". Vậy ta chứng minh câu phủ định bằng một vật chứng, và phản ví dụ chính là vật chứng ấy. Tìm ra nó bằng cách nào cũng được, miễn là kiểm tra lại.

Định lý về các tấm ván từ số $0$ đến số $39$ có hai chứng minh. Có người đã thử cả bốn mươi tấm, và đó là chứng minh theo trường hợp. Chứng minh cứu được ở mặt sau thì cho biết thêm lý do.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phản ví dụ | Một tấm ván mở ra dưới chân | Bác bỏ một câu nói về mọi thứ |
| Thỏa phần "nếu", hỏng phần "thì" | Căn phòng có số $9$ | Biết thứ nào mới được tính |
| Nghi phạm | Số $0$, một số âm, một nửa | Biết nên nhìn vào đâu trước |
| Câu hỏng | Phản ví dụ đi suốt một chứng minh | Tìm chỗ sai trong chứng minh |
| Câu được cứu | Tấm biểu ngữ cắt làm đôi | Giữ lại phần đúng |

## Thử nghĩ xem

1. "Nếu $p$ là số nguyên tố thì $2^p-1$ là số nguyên tố." Câu này đúng với $2$, $3$, $5$ và $7$, khi đó ta được $3$, $7$, $31$ và $127$. Hãy thử $p=11$. (Gợi ý: $23$.)
2. "Nếu tích $mn$ chia hết cho $4$ thì $m$ chia hết cho $4$ hoặc $n$ chia hết cho $4$." Cặp $m=3$, $n=5$ có phải là phản ví dụ không? Hãy tìm một phản ví dụ thật.
3. Với những số $x\neq0$ nào thì câu "$\tfrac1x\le1$" đúng? Bắt đầu bằng một phản ví dụ, rồi cứu lấy câu ấy.

::: {.answers}
**Lời giải.** 1. $2^{11}-1=2047=23\cdot89$. Vậy $11$ thỏa phần "nếu" mà hỏng phần "thì". 2. Không: $15$ không chia hết cho $4$, nên phần "nếu" không thỏa. Nhưng $m=n=2$ thì được, $2$ và $6$ cũng được: $12$ chia hết cho $4$, còn $2$ và $6$ thì không. 3. Với $x=\tfrac12$ thì vế trái bằng $2$. Câu ấy sai với mọi $x$ nằm giữa $0$ và $1$. Nó đúng với $x\ge1$ và cũng đúng với mọi $x$ âm, vì khi đó $\tfrac1x$ âm.
:::

## Ghi chú lịch sử

**Bốn mươi tấm ván của Euler.** Năm 1774, ở Berlin, một bức thư ngắn của Leonhard Euler được in trong tập kỷ yếu của Viện Hàn lâm cho năm 1772. Trong thư có nhận xét rằng $41-x+x^2$ cho ta số nguyên tố với mỗi số tự nhiên $x$ từ $0$ đến $40$. Thay $x$ bằng $n+1$ thì được $n^2+n+41$, đúng con số trên các tấm ván. Vậy câu này đúng ngay từ đầu, vì nó nói rõ nó đi được đến đâu.

*Nguồn: Leonhard Euler, thư gửi Bernoulli (E461), Nouveaux Mémoires de l'Académie royale des sciences de Berlin, tập cho năm 1772, trang 35 và 36, The Euler Archive.*

**Năm con số tốt.** Pierre de Fermat xét các số $2^n+1$, trong đó $n$ là lũy thừa của $2$. Với $n=1$, $2$, $4$, $8$ và $16$, ông đã kiểm tra rằng chúng là số nguyên tố, và ông tin rằng chuyện này không bao giờ dừng. Khi Euler xét số tiếp theo thì Fermat đã mất từ lâu. Số ấy là $2^{32}+1=4\,294\,967\,297$, và nó chia hết cho $641$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Prime numbers", MacTutor, Đại học St Andrews.*
