---
title: Có bao nhiêu số 0 ở cuối
form: 2
quote: "Tôi được trả công theo từng chữ số, và tôi không ân hận chút nào."
by: "Người thợ đá đã khắc cái cổng"
---

Cái cổng ở mốc 100 do một người thợ đá khắc. Ông được trả công theo từng chữ số, và nghe đâu chính ông chọn con số. Đó là tích của tất cả các mốc từ đầu đường đến đấy, $1\cdot2\cdot3\cdots100$, viết là $100!$, dài 158 chữ số. Số ấy chạy ngang vòm cổng thành năm hàng dài. Mưa để yên bốn hàng đầu, nhưng đã rửa trôi khúc cuối của hàng thứ năm. Ở khúc ấy ngày trước toàn chữ số 0, có điều không ai còn nhớ là bao nhiêu.

Bà Tullakarr có một lon sơn vàng và muốn tô lại các số 0. Oliver xin làm ngay. Cậu lý luận: tích có số 0 ở cuối là vì có thừa số mang số 0 đến. Vậy cứ tìm số 0 trong các thừa số: 10, 20, 30, ..., 90 mỗi số một chữ, 100 thì hai chữ. Tất cả là mười một. Cậu tô mười một số 0 tròn trịa, vàng óng, rồi lùi lại ngắm.

![Hình 1. Con số trên cổng. Khúc cuối của hàng dưới cùng đã bị mưa rửa trôi.](figs/01-vi.svg)

Đúng lúc đó bà Tullakarr tìm ra tờ giấy đòi tiền công ngày xưa. Trong giấy người thợ đá tính hai mươi bốn số 0. Oliver quả quyết là ông ta khai gian.

## Những số 0 kia từ đâu ra

Alice thử với một cái cổng nhỏ vừa trang vở. $1\cdot2\cdots10$ là $3\,628\,800$. Trong mười thừa số chỉ một số tận cùng bằng 0, thế mà tích lại có hai số 0 ở cuối. Số 0 thứ hai là do 2 và 5. Lúc đến, hai số này chẳng mang theo số 0 nào, nhưng gặp nhau thì thành 10.

Vậy mỗi số 0 ở cuối là một thừa số 2 gặp một thừa số 5. Phải hỏi trong $100!$ có bao nhiêu thừa số 2, bao nhiêu thừa số 5, và một con số trả lời được câu hỏi ấy dù chưa ai tính con số ấy ra. Mỗi số nguyên dương phân tích ra thừa số nguyên tố theo một cách duy nhất, không kể thứ tự. Vì thế có thể nói số nguyên tố $p$ có mặt bao nhiêu lần trong số $n$. Con số ấy gọi là **số mũ** của $p$ trong $n$, viết là $v_p(n)$. Chẳng hạn $40=2\cdot2\cdot2\cdot5$, nên $v_2(40)=3$, $v_5(40)=1$ và $v_7(40)=0$.

Khi nhân hai số, các thừa số nguyên tố của hai bên dồn vào một chỗ, không rơi mất thừa số nào:

$$v_p(m\cdot n)=v_p(m)+v_p(n).$$

Điều này đúng nhờ $p$ là số nguyên tố. Hãy thử với 6, không phải số nguyên tố. Trong $4$ không có thừa số 6, trong $9$ cũng không, vậy mà $4\cdot9=36$ có tới hai. Số 6 có thể tách làm hai nửa rồi trốn ở hai nơi. Số nguyên tố thì không có nửa nào để trốn.

## Đếm cùng những dấu ấy theo hai cách

Trong $30!$, tích của ba mươi mốc đầu tiên, có bao nhiêu thừa số 2? Mốc nào có bao nhiêu thừa số 2 thì Alice vẽ bấy nhiêu dấu phía trên. Mốc 6 được một dấu, mốc 12 hai dấu, mốc 16 bốn dấu, các mốc lẻ không có dấu nào.

![Hình 2. Trên mỗi mốc có số dấu bằng số thừa số 2 của mốc ấy. Đếm theo cột thì phải hỏi ba mươi mốc. Đếm theo hàng thì chỉ cần bốn con số.](figs/02-vi.svg)

Có thể đếm theo cột. Khi ấy phải hỏi từng mốc xem có mấy thừa số 2, và với một trăm mốc thì mất cả buổi chiều. Nhưng cũng có thể đếm theo hàng. Ở hàng dưới cùng, cứ hai mốc có một dấu, vậy là $15$ dấu. Ở hàng trên nữa, cứ bốn mốc có một dấu, được $7$. Rồi cứ tám mốc một dấu, $3$, và cứ mười sáu mốc một dấu, $1$. Cộng lại:

$$v_2(30!)=15+7+3+1=26.$$

Chẳng phải hỏi mốc nào. Dấu thứ hai của mốc 12 không bị bỏ quên, cũng không bị tính hai lần, vì dấu ấy nằm ở hàng thứ hai, hàng của các bội của 4. Đếm từ phía nào thì vẫn là những dấu ấy, và toàn bộ lý do của quy tắc nằm ở đó. Quy tắc đúng với mọi số nguyên tố $p$ và mọi $n$:

$$v_p(n!)=\Bigl\lfloor\frac np\Bigr\rfloor+\Bigl\lfloor\frac n{p^2}\Bigr\rfloor+\Bigl\lfloor\frac n{p^3}\Bigr\rfloor+\cdots$$

Dấu ngoặc này là phần nguyên, nghĩa là làm tròn xuống. Đến mốc $n$ có đúng $\lfloor n/p\rfloor$ bội của $p$, vì cứ $p$ mốc lại gặp một bội. Khi lũy thừa đã lớn hơn $n$ thì các số hạng sau đó đều bằng 0, nên tổng có chỗ dừng. Đây là **công thức Legendre**.

Giờ thì quay lại cái cổng.

| Số nguyên tố | Các hàng | Số lần có mặt trong $100!$ |
|---:|---|---:|
| 2 | 50 + 25 + 12 + 6 + 3 + 1 | 97 |
| 3 | 33 + 11 + 3 + 1 | 48 |
| 5 | 20 + 4 | 24 |
| 7 | 14 + 2 | 16 |
| 11 | 9 | 9 |

Có 97 thừa số 2 mà chỉ có 24 thừa số 5. Mỗi số 0 cần cả hai, nên phía ít hơn quyết định: đúng 24 số 0. Người thợ đá là người ngay thẳng. Oliver đã bỏ quên những thừa số 5 ăn mặc bình thường, nằm trong 5, 15, 35 và nhiều số khác. Cậu lại tưởng 25, 50 và 75 cũng như mọi người, trong khi mỗi số ấy có tới hai thừa số 5.

![Hình 3. Một trăm mốc trước cổng. Mốc xanh có một thừa số 5, mốc cam có hai. Oliver chỉ nhìn cột cuối cùng.](figs/03-vi.svg)

::: {.verse}
**Số 2 đợi số 5**

| Chín mươi bảy bạn số 2
| Ra sàn đứng đợi, nhìn hoài ngóng trông.
| Số 5 đến, đếm chưa đông:
| Hai mươi bốn bạn, xếp vòng bước ra.
|
| Mỗi đôi nhảy hết bài ca
| Để rơi một vệt tròn là số 0.
| Bảy mươi ba bạn vẫn mong,
| Uống trà, than: "Bọn mình đông quá chừng!"
:::

Oliver tô thêm mười ba số 0 nữa. Lần này các số 0 phải hơi gầy.

## Vẫn con số ấy, nhìn qua các chữ số

Còn một cách thứ hai để biết $30!$ có bao nhiêu thừa số 2, mà chẳng cần làm phép chia nào. Hãy tách 30 thành các lũy thừa của 2: $30=16+8+4+2$. Mỗi mảnh góp gì cho các hàng? Mảnh 16 góp $8$ cho hàng thứ nhất, $4$ cho hàng thứ hai, $2$ cho hàng thứ ba và $1$ cho hàng thứ tư, cộng lại là $15$, kém 16 một đơn vị. Mảnh 8 góp $4+2+1=7$, lại kém một. Mảnh 4 góp 3, mảnh 2 góp 1.

![Hình 4. Mỗi mảnh của 30 góp hết, chỉ giữ lại 1. Vậy 30 góp được 30 trừ đi số mảnh.](figs/04-vi.svg)

Mảnh nào cũng giữ lại 1 cho mình. Có bốn mảnh, nên có $30-4=26$ thừa số 2. Trong hệ nhị phân, tức cơ số 2, số 30 viết là $11110$, và số mảnh chính là tổng các chữ số. Với số nguyên tố khác cũng gần như vậy. Một mảnh $p^j$ góp $p^{j-1}+\dots+p+1$, tức là $\frac{p^j-1}{p-1}$: vẫn giữ lại một đơn vị, phần còn lại đem chia cho $p-1$. Gọi $s_p(n)$ là tổng các chữ số của $n$ khi viết trong cơ số $p$, thì

$$v_p(n!)=\frac{n-s_p(n)}{p-1}.$$

Thử lại với cái cổng. Trong cơ số 5, số 100 viết là $400$, vì $100=4\cdot25$. Tổng các chữ số là 4, và $(100-4)/4=24$. Cái cổng đã được đếm hai lần, bằng hai cách chẳng quen biết gì nhau, và vẫn là 24 số 0.

## Một cách chọn, mấy lần nhớ

Ngoài việc tô sơn vàng ra thì chuyện này dùng để làm gì? Giả sử bà Tullakarr có 30 ngọn đèn mà chỉ đủ dầu cho 10 ngọn. Số cách chọn mười ngọn ấy là hệ số nhị thức

$$\binom{30}{10}=\frac{30!}{10!\cdot20!}=30\,045\,015.$$

Đó là một số lẻ. Có cách nào biết trước mà không phải tính ra không? Trên tử có 26 thừa số 2. Dưới mẫu, $10!$ có $10-2=8$ và $20!$ có $20-2=18$ thừa số 2, vì $10=8+2$ và $20=16+4$ đều gồm hai mảnh. Cộng lại cũng là 26, nên chẳng còn dư thừa số 2 nào.

Hãy xem điều gì vừa xảy ra. Khi chia $m+n$ ngọn đèn thành $m$ ngọn sáng và $n$ ngọn tối, trong công thức chữ số các số $m+n$, $m$ và $n$ triệt tiêu nhau, chỉ còn lại các tổng chữ số:

$$v_p\binom{m+n}{m}=\frac{s_p(m)+s_p(n)-s_p(m+n)}{p-1}.$$

Vậy câu hỏi là: khi cộng hai số thì tổng các chữ số hụt đi bao nhiêu? Nếu không cột nào tràn thì không hụt chút nào. Nếu có cột tràn thì ta phải **nhớ**: cột ấy bỏ đi $p$, còn cột bên trái được thêm 1. Tổng các chữ số hụt đi $p-1$. Mỗi lần nhớ là một thừa số $p$.

![Hình 5. Hai phép cộng trong cơ số 2. Bên trái không phải nhớ, số cách chọn là số lẻ. Bên phải có ba lần nhớ, số cách chọn có ba thừa số 2.](figs/05-vi.svg)

Đó là **định lý Kummer**: số mũ của $p$ trong $\binom{m+n}m$ bằng số lần nhớ khi cộng $m$ với $n$ trong cơ số $p$.

| Hai phần | Số nguyên tố | Số lần nhớ | Số cách chọn | Số mũ của số nguyên tố ấy |
|---|---:|---:|---:|---:|
| 10 và 20 | 2 | 0 | 30 045 015 | 0 |
| 5 và 3 | 2 | 3 | 56 | 3 |
| 16 và 16 | 2 | 1 | 601 080 390 | 1 |
| 9 và 9 | 3 | 0 | 48 620 | 0 |

Số lớn chưa chắc đã có nhiều thừa số 2. Số thứ ba dài chín chữ số mà chỉ có một thừa số 2, vì $16+16$ chỉ phải nhớ một lần.

Alice vẽ mọi cách chọn với không quá 31 ngọn đèn, mỗi hàng ứng với một số ngọn đèn, và tô màu những ô có số cách chọn lẻ. Cô tưởng sẽ được một thứ như rắc tiêu. Hiện ra trên giấy lại là một tam giác ghép bằng những tam giác, mà những tam giác ấy lại ghép bằng tam giác.

![Hình 6. Hàng 0 đến hàng 31 của tam giác các hệ số nhị thức. Ô xanh là số lẻ, tức là cộng trong cơ số 2 không phải nhớ.](figs/06-vi.svg)

Lý do nằm ở các chữ số. Không phải nhớ nghĩa là hai phần không bao giờ cùng có chữ số 1 ở một cột. Đến hàng 16, phía trước xuất hiện một chữ số mới, còn các chữ số kia chạy lại từ 0. Vì thế cả bức tranh lặp lại hai lần: một lần chữ số 1 mới nằm ở phần thứ nhất, một lần nằm ở phần thứ hai. Thảo nào dưới mười sáu hàng đầu có hai bản sao, một bên trái, một bên phải.

## Con đường đã đi

![Hình 7. Từ những số 0 đến những lần nhớ.](figs/07-vi.svg)

Dưới chân cổng, người thợ đá có để lại mấy dòng ở chỗ chỉ trẻ con và mèo mới đọc được. Mèo Euclid ngồi rất lâu trước dòng cuối.

::: {.verse}
**Hỏi thăm người khổng lồ**

| Đừng tính ông ra số,
| Cứ dọc đường mà đi:
| p mốc, nhặt một dấu,
| Không sót một dấu gì.
|
| Đến p bình, p khối,
| Lại nhặt thêm một lần.
| Lũy thừa nào vượt cổng
| Thì thôi, khỏi bận chân.
|
| Chọn vài đèn trong đám,
| Viết cơ số p ra,
| Cộng hai phần, mỗi nhớ
| Là một p đó mà.
|
| Hỏi ông chia hết mấy,
| Ông đáp chẳng đắn đo.
| Đừng hỏi ông mấy chữ,
| Kẻo ông khoe mình to.
:::

Vậy là nhìn được vào bên trong một con số chưa ai tính ra. Tích trên cổng có đủ mọi nhà đến mốc 100, nhưng nhiều nhà có mặt tới mấy lần, chen chúc nhau. Muốn đếm nhà thì cần một con số có mỗi nhà đúng một lần. Alice thử một cách chọn chia làm hai nửa bằng nhau, 10 ngọn trong 20 ngọn đèn, rồi tìm các thừa số nguyên tố. Giữa mốc 10 và mốc 20 có các nhà 11, 13, 17 và 19. Cả bốn đều có mặt, mỗi nhà đúng một lần. Có phải chỉ là may không?

## Bí mật toán học

> **Số mũ:** với số nguyên tố $p$ và $n\ge1$, $v_p(n)$ là số $k$ lớn nhất sao cho $n$ chia hết cho $p^k$. Ta có $v_p(mn)=v_p(m)+v_p(n)$.
>
> **Công thức Legendre:** $v_p(n!)=\displaystyle\sum_{k\ge1}\Bigl\lfloor\frac n{p^k}\Bigr\rfloor=\frac{n-s_p(n)}{p-1}$, trong đó $s_p(n)$ là tổng các chữ số của $n$ viết trong cơ số $p$.
>
> **Định lý Kummer:** $\displaystyle v_p\binom{m+n}m$ bằng số lần nhớ khi cộng $m$ và $n$ trong cơ số $p$.

Cách đọc các ký hiệu: tổng theo $k\ge1$ trông như vô hạn, nhưng khi $p^k>n$ thì các số hạng đều bằng 0. Dạng thứ hai cho thấy ngay $v_p(n!)$ nhỏ hơn $\frac n{p-1}$. Vậy trong $n!$ có ít hơn $n$ thừa số 2, ít hơn $n/2$ thừa số 3 và ít hơn $n/4$ thừa số 5.

Vì sao lần nhớ nào cũng làm hụt $p-1$, kể cả khi chính số nhớ lại gây ra lần nhớ tiếp theo? Xét một cột có hai chữ số $a$ và $b$, có thể thêm một số 1 từ bên phải sang. Nếu tổng ít nhất bằng $p$ thì ta viết tổng ấy trừ đi $p$ và đưa 1 sang trái. Các chữ số viết ra hụt mất $p$, bên trái được thêm 1, và tổng ấy do đâu mà có thì không quan trọng. Tổng không bao giờ tới $2p$, vì nhiều nhất là $(p-1)+(p-1)+1=2p-1$. Vậy một cột không bao giờ đưa sang nhiều hơn 1.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $v_p(n)$ | Các thừa số nguyên tố dồn vào một chỗ | Hỏi một tích về các thừa số |
| Các số 0 ở cuối | Những số 2 đứng đợi số 5 | Biết $n!$ kết thúc ra sao |
| Công thức Legendre | Cùng những dấu ấy, đếm theo cột và theo hàng | Tìm $v_p(n!)$ bằng vài phép chia |
| Tổng các chữ số | Mảnh nào cũng giữ lại 1 | Tìm lại con số ấy từ các chữ số |
| Định lý Kummer | Một lần nhớ, một thừa số $p$ | Biết số cách chọn có chia hết cho $p$ không |

## Thử nghĩ xem

1. $1000!$ có bao nhiêu số 0 ở cuối? Và vì sao $24!$ có bốn số 0, mà $25!$ lại có sáu?
2. Số cách chọn $n$ ngọn trong $2n$ ngọn đèn luôn là số chẵn, với $n\ge1$. Nhìn vào các lần nhớ, vì sao lại thế?
3. Hàng 5 của Hình 6 có mấy số lẻ, và điều đó liên quan gì đến cách viết $5=101$ trong cơ số 2?

::: {.answers}
**Lời giải.** 1. Có $200+40+8+1=249$ thừa số 5, còn thừa số 2 thì nhiều hơn hẳn, vậy có 249 số 0. Riêng mốc 25 mang đến một lúc hai thừa số 5, và cả hai đều có số 2 đợi sẵn. 2. Ta cộng $n$ với chính nó trong cơ số 2. Ở một cột nào đó $n$ có chữ số 1, và ở đó $1+1$ bị tràn. Vậy có ít nhất một lần nhớ, tức ít nhất một thừa số 2. 3. Hàng ấy là 1, 5, 10, 10, 5, 1, có bốn số lẻ. Để không phải nhớ, mỗi chữ số 1 của số 5 phải về hẳn một trong hai phần. Hai chữ số 1, mỗi chữ số có hai chỗ để về, vậy có $2\cdot2=4$ cách.
:::

## Ghi chú lịch sử

**Một tổng và các chữ số.** Năm 1808, Adrien-Marie Legendre cho biết chính xác lũy thừa của một số nguyên tố trong $n!$, bằng cả hai dạng: tổng các phần nguyên và tổng các chữ số. Năm 1852, Ernst Kummer đi thêm một bước: ông thấy số mũ trong một hệ số nhị thức là số lần nhớ. Vậy cái việc mà học trò nào cũng làm ngoài lề giấy, viết một số 1 nho nhỏ để nhớ, lại có ý nghĩa trong số học: số lần nhớ cho biết một số nguyên tố có mặt bao nhiêu lần trong số cách chọn, đúng như ở Hình 5.

*Nguồn: A. Granville, "Arithmetic Properties of Binomial Coefficients I", phần mở đầu.*

**Những hàng đếm bằng lũy thừa của 2.** Năm 1899, James Glaisher nhận thấy hàng nào của tam giác Pascal cũng có số lượng số lẻ là một lũy thừa của 2. Hàng 5 có 4 số lẻ, hàng 31 có 32. Nhìn vào chính các số thì chẳng đoán ra: hàng 5 là 1, 5, 10, 10, 5, 1. Lý do nằm trong cách viết số thứ tự của hàng ở cơ số 2, nơi mỗi chữ số 1 có thể về bên trái hoặc bên phải. Với những ô xanh của Alice, người ta nhìn thấy điều ấy trước khi chứng minh được.

*Nguồn: A. Granville, "Arithmetic Properties of Binomial Coefficients I", phần số học sơ cấp.*
