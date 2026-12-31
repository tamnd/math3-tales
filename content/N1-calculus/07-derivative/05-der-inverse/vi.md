---
title: Bà thợ xay đọc ngược
form: 2
quote: "Ai cũng hỏi bao giờ tôi đầy. Chẳng ai hỏi tôi có muốn đầy hay không."
by: "Chiếc bao thứ mười, vẫn còn rỗng"
---

Suốt ba mươi năm, chưa ai hỏi bà thợ xay mỗi giờ bà xay được mấy bao. Người ta đến bên cửa sổ và nói: "Cho thêm một bao nữa. Chờ bao lâu hả bà?" Suốt ba mươi năm bà đáp "Không lâu đâu", và có người lỡ xe, có người lỡ bữa tối, có người lỡ một đám cưới. Lúc này bên cửa sổ là một bác đánh xe đứng giữa tuyết. Còn $25$ phút nữa xe trượt của bác phải lên đường. Trên xe đã có chín bao đầy, và bác muốn thêm bao thứ mười.

Bà thợ xay mở sổ. Bà mở cửa nước từng ngón tay một, nên cối quay nhanh dần suốt ngày. Trong sổ, cột trái là số giờ cối chạy, cột phải là số bao. Sau $t$ giờ có $\frac{t^2}4$ bao. "Cái gì cũng có trong này," bà nói, "chỉ là viết ngược." Bà đặt ngón tay vào cột phải rồi kéo sang trái. *Biết mỗi giờ xay được mấy bao, làm sao tìm ra thời gian cho một bao?*

## Cuốn sổ đọc từ phải sang trái

Đọc từ trái sang phải, cuốn sổ là một hàm số $f$: đưa vào số giờ, lấy ra số bao. Đọc từ phải sang trái thì cũng là một hàm số: đưa vào số bao, lấy ra số giờ. Đó là **hàm số ngược** của Chương 6. Ở đây ta gọi là $g$.

| Số giờ $t$ | Số bao $f(t)=\frac{t^2}4$ |
|---:|---:|
| 2 | 1 |
| 4 | 4 |
| 6 | 9 |
| 8 | 16 |

Chín bao ứng với sáu giờ chạy máy, nên $f(6)=9$ và $g(9)=6$. Nói chung, số giờ cho $s$ bao là $g(s)=2\sqrt s$.

![Hình 1. Cùng một cuốn sổ, đọc theo hai chiều. Đường màu cam bắt đầu từ số bao.](figs/01-vi.svg)

Sau $6$ giờ chạy máy, cối có tốc độ $f'(6)=\frac62=3$ bao mỗi giờ. Một giờ được ba bao thì một bao cần một phần ba giờ, tức là $20$ phút. Phải lật ngược con số, và lật luôn cả đơn vị: bao mỗi giờ thành giờ mỗi bao. Số $\frac13$ là **nghịch đảo** của $3$. Đừng lẫn nghịch đảo với hàm số ngược. Nghịch đảo thì lật một con số, còn hàm số ngược thì đảo câu hỏi, từ "được mấy bao?" thành "mất mấy giờ?".

## Mười ba phút

Oliver thì nhanh hơn. Cậu biết $f'(t)=\frac t2$. Bác đánh xe có chín bao, nên cậu thay chín vào và được $4{,}5$ bao mỗi giờ. Lật ngược lại, được hơn mười ba phút một chút. "Mười ba phút!" cậu gọi với ra cửa sổ, và bác đánh xe cởi một chiếc ủng, ngồi sưởi chân.

Mười ba phút sau, bao mới đầy hai phần ba. Đến $19\frac12$ phút bà mới buộc miệng bao, còn bác đánh xe có hai bàn chân ấm và một chiếc ủng lạnh ngắt. Hỏng ở đâu? Chín là số *bao*, mà muốn dùng $f'$ thì phải đưa vào số *giờ*. Chạy được chín giờ thì đúng là cối xay $4{,}5$ bao mỗi giờ, nhưng cối mới chạy có sáu giờ.

![Hình 2. Mười ba phút thì được gì: một bao đầy hai phần ba. Sau mười chín phút rưỡi bao mới đầy, và xe trượt vẫn đi đúng giờ.](figs/02-vi.svg)

Phải làm như sau: từ chín bao quay *về* sáu giờ, đọc tốc độ $3$ ở đó, rồi lật ngược.

Con số $20$ phút cũng chưa thật đúng. Trong lúc bao đang đầy, cối vẫn quay nhanh thêm, nên bao thứ mười cần ít hơn một chút, còn bao thứ chín đã cần nhiều hơn một chút, $20{,}6$ phút. Nhưng với một phần nhỏ $k$ của bao thì con số càng lúc càng khớp:

| Phần $k$ của một bao | Thời gian cho phần ấy, chia cho $k$ |
|---:|---:|
| 1 | 19,47 phút |
| 0,1 | 19,94 phút |
| 0,01 | 19,99 phút |

::: {.verse}
**Thêm một bao**

| Hỏi bao, bao cứ lặng thinh,
| Đồng hồ mới tính cho mình được ngay.
| Cối quay đã sáu tiếng nay,
| Mỗi giờ ba chiếc xếp đầy bên sông.
| Thêm bao nữa, có lâu không?
| Một phần ba tiếng là xong, bác à.
:::

## Trục đứng thành trục ngang

Không cần cối cũng nhìn ra được. Đồ thị của $f$ có trục ngang là số giờ, trục đứng là số bao. Đồ thị của $g$ có trục ngang là số bao, trục đứng là số giờ. Vẫn là đường cong ấy, chỉ có hai trục đổi chỗ cho nhau. Đó là phép đối xứng qua đường chéo $y=x$, đường đứt nét trong Hình 3. Một tam giác nhỏ dưới tiếp tuyến ở hình này đi ngang $1$, lên $3$ thì ở hình kia đi ngang $3$, lên $1$.

![Hình 3. Bên trái là số bao theo giờ, bên phải là số giờ theo bao. Vẫn là tam giác ấy, chỉ bị lật.](figs/03-vi.svg)

Độ dốc $m$ thành độ dốc $\frac1m$, trước hết với đường thẳng qua hai điểm, sau đó với tiếp tuyến. Tính ra thì như sau. Cho $b=f(a)$, và cho $b$ thay đổi một lượng nhỏ $k\ne0$. Khi ấy số giờ đổi từ $a$ thành $a+h$, trong đó $f(a+h)=b+k$. Ta có $k=f(a+h)-f(a)$, và

$$\frac{g(b+k)-g(b)}k=\frac h{f(a+h)-f(a)}.$$

Vế phải là tỉ sai phân của $f$, bị lật ngược. Khi $k$ tiến về $0$ thì $h$ cũng tiến về $0$: một mẩu bao rất nhỏ chỉ cần rất ít thời gian. (Mục sau sẽ nói khi nào thì chắc chắn như thế.) Do đó tỉ sai phân của $f$ tiến tới $f'(a)$, và cả vế phải, tức là một chia cho tỉ số ấy, tiến tới $\frac1{f'(a)}$:

$$g'(b)=\frac1{f'(a)}\qquad\text{với }b=f(a).$$

Vế trái lấy tại $b$, vế phải lấy tại $a$. Oliver thì đã lấy $f'$ tại $b$.

## Ba ngày xấu

Phép tính vừa rồi đã dùng ba điều mà không nói ra, và mỗi điều ứng với một ngày xấu.

Ngày xấu thứ nhất, bác thợ làm bánh đến lấy bột, mà lấy nhanh hơn cối xay. Buổi trưa có chín bao, sau đó chỉ còn bảy, đến tối lại chín. Hỏi "Lúc nào thì có chín bao?" sẽ có hai câu trả lời, và cuốn sổ không đọc từ phải sang trái được nữa. Vì thế $f$ phải đi hẳn một chiều, lúc nào cũng tăng hoặc lúc nào cũng giảm.

Ngày xấu thứ hai, một người hàng xóm đặt xuống ba bao cùng lúc. Số bao nhảy từ chín lên mười hai. Chẳng ai nói được lúc nào có mười một bao, vì chuyện ấy chưa từng xảy ra. Vậy $f$ không được có bước nhảy. Nếu $f$ liên tục trên một khoảng và đi hẳn một chiều thì theo Chương 6, $g$ cũng được xác định trên một khoảng và cũng liên tục. Nhờ vậy mà ta nói được "$h$ cũng tiến về $0$".

Ngày xấu thứ ba thì ngày nào cũng gặp, vào buổi sáng. Tại thời điểm $0$, cối đứng yên, $f'(0)=0$. Với tốc độ ấy, một bao mất bao lâu? $\frac10$ không phải là số. Một phần trăm bao đầu tiên mất $\frac15$ giờ, cứ đà ấy thì một bao mất $20$ giờ. Tính theo một phần mười nghìn bao đầu tiên thì thành $200$ giờ. Trong gương, chỗ khởi đầu bằng phẳng hóa thành bức tường. Đồ thị của $\sqrt s$ dựng đứng tại $0$, và ở đó không có đạo hàm. Vết nứt trên chiếc đĩa ở Chương 7.3 cũng vậy, vì căn bậc ba là hàm ngược của $x^3$, mà $x^3$ thì nằm phẳng tại $0$. Vậy $f'(a)$ không được bằng $0$.

![Hình 4. Ba ngày xấu: chín bao ứng với hai thời điểm, mười một bao không ứng với thời điểm nào, và khởi đầu bằng phẳng hóa thành bức tường trong gương.](figs/04-vi.svg)

::: {.verse}
**Trong gương**

| Ngoài này ngang có một,
| Mà leo lên những ba.
| Vào gương, ngang và đứng
| Đổi chỗ, dốc thoải ra.
|
| Chỗ nào ngoài này phẳng,
| Trong gương thành bức tường.
| Tường thì dốc bao nhiêu?
| Không có số mà lường.
:::

## Mọi căn cùng một lúc

Không bán bột thì điều này dùng để làm gì? Ở Chương 7.1, ta phải có một mẹo riêng cho căn bậc hai. Bây giờ ta tìm được mọi căn cùng một lúc. Lấy căn bậc ba tại $8$. Đó là hàm ngược của $x^3$. Từ $8$ ta quay về $2$, tại đó $x^3$ có độ dốc $3\cdot2^2=12$, lật ngược thì được $\frac1{12}$. Với số $y>0$ bất kỳ, ta quay về $\sqrt[3]y$:

$$\bigl(\sqrt[3]y\bigr)'=\frac1{3\,\bigl(\sqrt[3]y\bigr)^2}.$$

Căn bậc ba còn viết được thành lũy thừa, $\sqrt[3]y=y^{\frac13}$. Viết thế thì hợp với quy tắc lũy thừa của lũy thừa, vì $\bigl(y^{\frac13}\bigr)^3=y^{\frac13\cdot3}=y$. Còn $y^{-s}$ là cách viết gọn của $\frac1{y^s}$. Khi ấy kết quả của ta là $\frac13\,y^{-\frac23}$, mà $-\frac23$ chính là $\frac13-1$. Lại là quy tắc lũy thừa! Thay $3$ bằng $n$, ta làm y như vậy:

$$\bigl(y^{\frac1n}\bigr)'=\frac1n\,y^{\frac1n-1}.$$

**Số hữu tỉ** là phân số $\frac pq$ của hai số nguyên. Lũy thừa $x^{\frac pq}$ là lũy thừa bậc $p$ của căn bậc $q$, nên quy tắc của hàm hợp ở Chương 7.4 cho ta đạo hàm. Với số mũ âm thì dùng quy tắc cho $\frac1g$:

$$\left(\frac1{x^s}\right)'=-\frac{s\,x^{s-1}}{x^{2s}}=-s\,x^{-s-1}.$$

Như vậy, với $x>0$, ta có $(x^r)'=r\,x^{r-1}$ cho mỗi số hữu tỉ $r$.

## Cuốn sổ của bà nội

Trên giá còn một cuốn sổ thứ hai, của bà nội bà thợ xay. Cụ không bắt đầu với cối đứng yên, và cụ mở cửa nước mạnh tay hơn. Sau $t$ giờ cụ có $t+t^3$ bao. Cả hai số hạng đều tăng mãi, nên cuốn sổ này cũng đọc được từ phải sang trái. Lúc nào thì cụ có $s$ bao? Phải giải $t+t^3=s$ để tìm $t$, mà phương trình này không có công thức nào đơn giản. Oliver đã định cất cuốn sổ lên giá.

Nhưng cần gì công thức? Ta hỏi tại hai bao. Một giờ cho $1+1=2$, nên $g(2)=1$. Tốc độ lúc ấy là $1+3\cdot1^2=4$ bao mỗi giờ. Suy ra $g'(2)=\frac14$, mỗi bao một phần tư giờ. Ta chỉ biết đúng một giá trị của $g$, thế mà vẫn có độ dốc tại đó.

![Hình 5. Cuốn sổ của cụ. Từ 2 bao, ta quay về 1 giờ, và ở đó độ dốc là 4. Sau 2 giờ độ dốc là 13, nhưng có ai hỏi chỗ ấy đâu.](figs/05-vi.svg)

Ai thay số hai vào đây thì được $1+3\cdot2^2=13$ và hứa xong một bao trong chưa đầy năm phút. Bác đánh xe đã đi ủng vào, và không muốn nghe thêm lời hứa nào nữa.

| Hỏi tại | Số giờ chạy máy | Tốc độ lúc ấy | Thời gian cho một bao |
|---|---:|---:|---:|
| 9 bao, sổ bà thợ xay | 6 | 3 | $\frac13$ giờ |
| 2 bao, sổ của cụ | 1 | 4 | $\frac14$ giờ |
| 0 bao, sổ bà thợ xay | 0 | 0 | không có số nào |

## Con đường đã đi

![Hình 6. Từ khung cửa sổ tới cuốn sổ của cụ.](figs/06-vi.svg)

Bao thứ mười nằm trên xe trượt năm phút trước lúc xe đi. Cạnh bao bột là giáo sư Abel, tay bưng chén trà bà thợ xay đã rót đầy tới miệng. Xe vừa chuyển bánh, nửa chén trà hắt cả vào lòng ông. Sau đó xe chạy nhanh hơn nhiều qua cánh đồng bằng phẳng, vậy mà chỗ trà còn lại nằm trong chén yên như nằm trong tủ. "Thế thì không phải tại tốc độ," giáo sư nói và nhìn xuống quần mình. Vậy thì tại cái gì?

## Bí mật toán học

> **Định lý (đạo hàm của hàm số ngược).** Cho $f$ liên tục và đơn điệu nghiêm ngặt trên một khoảng, và $g$ là hàm số ngược của $f$. Nếu $f$ khả vi tại $a$ và $f'(a)\ne0$ thì $g$ khả vi tại $b=f(a)$, và
> $$g'(b)=\frac1{f'(a)}=\frac1{f'(g(b))}.$$
>
> **Căn và lũy thừa.** Với mỗi số hữu tỉ $r$ và mỗi $x>0$,
> $$(x^r)'=r\,x^{r-1}.$$

"Đơn điệu nghiêm ngặt" nghĩa là luôn tăng hoặc luôn giảm, không có chỗ nào giữ nguyên giá trị. Dạng cuối của dòng thứ nhất đọc từ trong ra ngoài: từ $b$ quay về $g(b)$, lấy $f'$ ở đó, rồi lật ngược.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm số ngược | Cuốn sổ đọc từ phải sang trái | Đi từ số bao về số giờ |
| Độ dốc $\frac1m$ | Tam giác bị lật | Tốc độ của hàm ngược |
| Đúng chỗ | Bác đánh xe đi một chiếc ủng | Quay về $a$ trước, rồi mới lấy $f'(a)$ |
| $f'(a)\ne0$ | Khởi đầu phẳng hóa thành bức tường | Cho biết căn không có độ dốc ở đâu |
| Không cần công thức | Cuốn sổ của cụ | Một giá trị và một độ dốc là đủ |

## Thử nghĩ xem

1. Cho $f(x)=x^5+2x-1$, và $g$ là hàm ngược. Hàm $f$ luôn tăng. $g'(2)$ bằng bao nhiêu?
2. Tìm đạo hàm của $x^{\frac23}$ với $x>0$, và của $\sqrt[3]{x^2+1}$ với mọi $x$.
3. Oliver muốn đọc ngược $x^2$ trên khoảng $(-1;1)$. Đó là ngày xấu nào trong ba ngày?

::: {.answers}
**Lời giải.** 1. Ta tìm $x$ sao cho $f(x)=2$. Đó là $1$, vì $1+2-1=2$. Có $f'(x)=5x^4+2$, nên $f'(1)=7$ và $g'(2)=\frac17$. 2. Đạo hàm thứ nhất là $\frac23x^{-\frac13}$. Hàm thứ hai là hàm số nằm trong hàm số: $\frac13(x^2+1)^{-\frac23}\cdot2x$. Giá trị bên trong $x^2+1$ luôn ít nhất là $1$, nên căn không bao giờ đứng ở chỗ xấu $0$. 3. Ngày thứ nhất: $x^2$ giảm rồi mới tăng, và $\frac14$ là giá trị tại $\frac12$ lẫn tại $-\frac12$. Nếu chỉ lấy $(0;1)$ thì đọc ngược được.
:::

## Ghi chú lịch sử

**Hai điểm trên hai đường thẳng.** Để giải thích các lôgarit của mình, in năm 1614, John Napier dùng hai điểm cùng xuất phát với cùng tốc độ. Một điểm chạy đều trên đường của mình. Điểm kia có trước mặt một đoạn đường dài cố định, và ở chỗ nào tốc độ cũng bằng quãng đường còn lại. Vì thế điểm này càng đi càng chậm. Napier gọi quãng đường mà điểm chạy đều đã đi là lôgarit của quãng đường còn lại của điểm kia. Đọc theo cách ngày nay, điểm đi chậm cho quãng đường còn lại như một hàm số của thời gian. Lôgarit chính là hàm số ấy đọc ngược, từ quãng đường về thời gian.

*Nguồn: J. J. O'Connor và E. F. Robertson, "John Napier", MacTutor.*
