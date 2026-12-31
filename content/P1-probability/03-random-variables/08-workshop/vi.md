---
title: Xưởng thực hành trên bến
form: 2
quote: Ai cũng được quay bánh lái. Con tàu nào hiện ra thì phải trả lại bến trước chín giờ tối.
by: Giấy dán trên cửa chòi đò
---

Sáng thứ Hai, người lái đò treo bánh lái xuống thấp hơn cho ai cũng với tới, rồi chèo sang bờ bên kia, mà trong chòi vẫn nghe ông nói rõ mồn một. Trên bàn có hai tờ giấy từ hôm Chủ nhật, một băng giấy, một cây thước và một cái cốc. Ba thí nghiệm dưới đây làm theo thứ tự nào cũng được. Thí nghiệm nào cũng bắt đầu bằng một lần đoán.

## Phòng thí nghiệm

### 1. Hai tờ giấy

Mỗi tờ ghi 32 chuyến tàu dầu đèn tập dượt, theo đúng thứ tự tàu vào. Một tờ là của bánh lái, được quay 32 lần. Tờ kia do cậu bé cọ ván cầu bịa ra. Bạn cần một cây bút chì.

![Hình 1. Hai tờ giấy, mỗi tờ 32 giờ vào bến. Một tờ chưa từng thấy bánh lái.](figs/02-vi.svg)

**Tờ nào là tờ bịa?** Oliver thử bằng đường cong trước. Trên cả hai tờ đều có 8 chuyến vào đúng 4 giờ 10, vừa bằng một phần tư. Cậu đặt đường cong của từng tờ lên đường cong thật. Với tờ thứ nhất, khoảng hở lớn nhất là 0,05, với tờ thứ hai là 0,08. Vậy, cậu nói, chính là tờ thứ hai. Bạn có đồng ý không?

Alice thì không. Đường cong chỉ cho biết các giờ trải ra thế nào, còn thứ tự thì mất hẳn. Vì vậy, trước khi nhìn, cô viết ra giấy điều cô sẽ đếm. Cứ bốn chuyến là một hàng ngang. Có bao nhiêu hàng ngang mà trong đó *đúng một* chuyến vào lúc 4 giờ 10?

Nếu bánh lái không nhớ những lần quay trước thì tính được. Một trong bốn chuyến phải đúng giờ, với xác suất $\tfrac14$, còn ba chuyến kia thì không, mỗi chuyến với xác suất $\tfrac34$. Chuyến đúng giờ có bốn chỗ để đứng:

$$4\cdot\tfrac14\cdot\left(\tfrac34\right)^3=\tfrac{27}{64}\approx0{,}42$$

Vậy trong 8 hàng ngang, trung bình có chừng 3 đến 4 hàng như thế. Bạn hãy đếm đi, rồi mới đọc tiếp.

| Hàng ngang | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tờ thứ nhất, số chuyến lúc 4h10 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Tờ thứ hai, số chuyến lúc 4h10 | 0 | 3 | 0 | 1 | 0 | 2 | 1 | 1 |

Tờ thứ nhất có đúng một chuyến trong mỗi hàng, cả 8 hàng đều vậy. Bánh lái làm được điều này với xác suất $\left(\tfrac{27}{64}\right)^8$, khoảng 1 phần 1 000. Đó không phải là chứng minh, nhưng cậu bé thì đỏ đến tận mang tai. Cậu biết trung bình bốn chuyến có một chuyến đúng giờ, nên cứ bốn chuyến cậu lại rải một chuyến như thế. Bánh lái không nhớ lần trước ra gì, nên chẳng bù cho lần sau. Ở hàng thứ hai, nó cho ba chuyến đúng giờ liền nhau, rồi trong bảy chuyến tiếp theo không có chuyến nào.

### 2. Quy tắc nào làm ra đống này?

Thí nghiệm tiếp theo cần bánh lái, nhưng không cần tàu dầu đèn. Ta quay, đọc số $u$, làm một phép tính theo quy tắc, rồi đặt một hạt đậu ở kết quả, giữa 0 và 1. Sau nhiều lần quay, đậu dồn thành đống. Đây là bốn quy tắc. Hai quy tắc đầu cần một lần quay, hai quy tắc sau cần hai lần, $u$ và $v$.

1. $u\cdot u$
2. $\sqrt u$
3. điểm chính giữa $u$ và $v$
4. số lớn hơn trong hai số $u$ và $v$

::: {.play #pea-heap}
![](figs/01-vi.svg)

**Quy tắc nào làm ra một đống cao dần từ trái sang phải, đi theo đường thẳng trong hình?** Hãy chọn trước khi quay. Có phải chỉ có một quy tắc không?

Trên giấy thì làm thế này. Vẽ mười ô từ 0 đến 1. Lấy mười mẩu giấy ghi các số 0,05; 0,15 và cứ thế đến 0,95, rồi bỏ vào cốc. Rút một mẩu, hoặc rút hai mẩu mà mẩu đầu đã trả lại cốc trước khi rút mẩu sau, làm theo quy tắc của bạn và chấm một chấm phía trên ô ấy. Số nằm đúng ranh giới hai ô thì tính vào ô bên phải. Ba mươi chấm là đã thấy hình dạng.
:::

Đây là kết quả. Bạn hãy đoán xong rồi mới đọc.

![Hình 2. Bốn đống đậu sau rất nhiều lần quay. Đường nét đứt là đường dốc cần tìm.](figs/05-vi.svg)

Hai cột cuối là xác suất rơi vào ô thấp nhất và ô cao nhất trong mười ô.

| Quy tắc | Xác suất không quá $x$ | Ô thấp nhất | Ô cao nhất |
|---|---|---:|---:|
| $u\cdot u$ | $\sqrt x$ | 0,32 | 0,05 |
| $\sqrt u$ | $x^2$ | 0,01 | 0,19 |
| chính giữa $u$ và $v$ | $2x^2$ đến $\tfrac12$, rồi $1-2(1-x)^2$ | 0,02 | 0,02 |
| số lớn hơn | $x^2$ | 0,01 | 0,19 |

Đường dốc bắt đầu từ 0, nên phần bên dưới là một hình tam giác trải từ 0 đến 1. Diện tích phải bằng 1, vậy ở cuối tam giác cao 2, và độ dày tại $x$ là $2x$. Từ 0 đến $x$ là một tam giác nhỏ hơn, rộng $x$, cao $2x$, diện tích $x^2$. Đó chính là đường cong $F$. Đọc ngược lại ta được $\sqrt u$, như ở truyện 3.7.

Nhưng quy tắc thứ tư cũng làm ra đúng đống ấy. Số lớn hơn không quá $x$ khi *cả hai* số không quá $x$, và với hai lần quay độc lập, điều này có xác suất $x\cdot x$.

Quy tắc thứ nhất là phí của tàu muối, dày ở bên trái. Quy tắc thứ ba làm ra một mái nhà. Mọi cặp $u$, $v$ lấp đầy một hình vuông cạnh 1, và những phần có diện tích bằng nhau thì có khả năng như nhau. Với $x$ không quá $\tfrac12$, điểm giữa không quá $x$ khi $u+v$ không quá $2x$. Điều kiện này cắt ra một góc của hình vuông: một tam giác vuông có hai cạnh dài $2x$, diện tích $2x^2$. Với $x$ lớn hơn $\tfrac12$ thì ta bớt đi góc đối diện.

### 3. Băng giấy trong bếp

Cắt một băng giấy dài 20 xentimét. Bỏ vào cốc 20 mẩu giấy ghi các số từ 1 đến 20. Rút một mẩu và bớt đi một nửa: mẩu ghi số 7 nghĩa là chỗ cách đầu bên trái 6,5 xentimét. Gấp băng giấy ở đó. Đo đoạn ngắn và đoạn dài, trả mẩu giấy vào cốc, và làm như thế 20 lần.

Đoạn ngắn bằng mấy phần đoạn dài? Hãy đoán một con số sao cho chừng một nửa số lần gấp cho tỉ số lớn hơn, nửa kia cho tỉ số nhỏ hơn.

![Hình 3. Nếu nếp gấp nằm trong quãng xanh ở giữa thì đoạn ngắn ít nhất bằng một phần ba đoạn dài.](figs/03-vi.svg)

| Đoạn ngắn so với đoạn dài | không quá 1/3 | không quá 1/2 | không quá 1 |
|---|---:|---:|---:|
| Xác suất | 1/2 | 2/3 | 1 |

Trung vị là một phần ba. Cách chắc chắn của truyện 3.6 cho thấy điều đó. Cho băng giấy dài 1 và đoạn ngắn dài $s$. Độ dài này rải đều từ 0 đến $\tfrac12$, nên xác suất để đoạn ngắn không quá $s$ là $2s$. Đoạn dài là $1-s$, và tỉ số là $\tfrac s{1-s}$. Khi nào tỉ số không quá $r$? Nhân hai vế với $1-s$ rồi dồn những gì có $s$ về một bên:

$$s\le r-rs,\qquad s(1+r)\le r,\qquad s\le\frac r{1+r}$$

Vậy xác suất là $\tfrac{2r}{1+r}$, và với $r=\tfrac13$ ta được $\tfrac{2/3}{4/3}=\tfrac12$. Trong 20 mẩu giấy của bạn, 10 mẩu cho hơn một phần ba: các số từ 6 đến 15.

## Câu đố

1. Những hàm nào sau đây là hàm phân phối? (a) 0 cho đến $x=0$, rồi $x^2$ cho đến 1, rồi 1. (b) 0 với $x\le0$ và 1 với $x>0$. (c) 0 với $x<0$, rồi $\tfrac{1+x}3$ với $0\le x<1$, rồi 1.
2. Một hàm mật độ là $c\,x^2$ từ 0 đến 2 và 0 ở nơi khác. $c$ bằng bao nhiêu? Xác suất để lớn hơn 1 là bao nhiêu, và trung vị nằm ở đâu? Diện tích dưới $x^2$ từ 0 đến $x$ là $\tfrac{x^3}3$.
3. Tại $k=1,2,3,\ldots$ có những cột cao $\tfrac c{k(k+1)}$. $c$ bằng bao nhiêu? Xác suất để được ít nhất $n$ là bao nhiêu? Hãy dùng $\tfrac1{k(k+1)}=\tfrac1k-\tfrac1{k+1}$.
4. Một con xúc xắc cân đối cho số $X$. Khoảng cách $|X-3|$ có những cột nào?
5. Bạn quay bánh lái mười lần. Xác suất để số lớn nhất hơn 0,9 là bao nhiêu? Còn để số nhỏ nhất hơn 0,1?
6. Một đồng xu cân đối cho $X=0$ hoặc $X=1$. $F(X)$ nhận những giá trị nào? Đó có phải là một số ngẫu nhiên đều giữa 0 và 1 không?
7. Chủ nhật, mỗi người trong tám người có vé đến với xác suất $\tfrac12$, độc lập với những người khác. Người lái đò phải có bao nhiêu chiếc đệm để đủ dùng với xác suất ít nhất 0,9? Trong 256 câu chuyện của Chủ nhật, 163 câu chuyện có không quá 4 khách, 56 có 5 khách và 28 có 6 khách.
8. Gọi $X$ là độ trễ của tàu thư. $X$ và $-X$ có cùng phân phối không? Xác suất để chúng bằng nhau là bao nhiêu?
9. Một hàm phân phối có thể có bao nhiêu bước nhảy lớn hơn $\tfrac1{10}$? Còn lớn hơn $\tfrac1{100}$ thì bao nhiêu?

::: {.answers}
**Lời giải.**

1. (a) và (c). Ở (b), giá trị tại 0 là giá trị phía dưới, nên tại đó đường cong không liên tục phải. (c) nhảy $\tfrac13$ tại 0 và $\tfrac13$ tại 1, và điều đó được phép.
2. Diện tích là $c\cdot\tfrac83$, vậy $c=\tfrac38$. Khi đó $F(x)=\tfrac{x^3}8$ với $x$ từ 0 đến 2. Lớn hơn 1 có xác suất $\tfrac78$. Trung vị là số có $x^3=4$, khoảng 1,59.
3. Tổng của $n$ hiệu đầu tiên là $1-\tfrac1{n+1}$, vì các số ở giữa triệt tiêu nhau. Tổng này tiến tới 1, vậy $c=1$. Ít nhất $n$ là trái lại của không quá $n-1$, nên xác suất là $\tfrac1n$.
4. Các số từ 1 đến 6 có khoảng cách 2, 1, 0, 1, 2, 3. Vậy các cột là $\tfrac16$ tại 0, $\tfrac26$ tại 1, $\tfrac26$ tại 2 và $\tfrac16$ tại 3.
5. Số lớn nhất không quá 0,9 khi cả mười số không quá 0,9, và điều này có xác suất $0{,}9^{10}\approx0{,}35$. Vậy số lớn nhất hơn 0,9 với xác suất 0,65. Số nhỏ nhất hơn 0,1 khi cả mười số hơn 0,1, cũng khoảng 0,35.
6. $F(0)=\tfrac12$ và $F(1)=1$, mỗi giá trị với xác suất $\tfrac12$. Đó không phải là số ngẫu nhiên đều, vì số ngẫu nhiên đều không có những cục như thế. $F$ có bước nhảy, và khi ấy đường trở về bánh lái bị hỏng.
7. Sáu. Năm chiếc đủ với xác suất $\tfrac{219}{256}\approx0{,}86$, sáu chiếc đủ với xác suất $\tfrac{247}{256}\approx0{,}96$. Sáu là phân vị ở mức 0,9.
8. Có, vì hàm mật độ $\tfrac32-6x^2$ ở bên trái và bên phải như nhau. Hai số chỉ bằng nhau khi $X=0$, và điều này có xác suất 0.
9. Nhiều nhất là chín, vì mười bước nhảy như thế cộng lại sẽ hơn 1. Cũng vậy, có nhiều nhất 99 bước nhảy lớn hơn $\tfrac1{100}$.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Làm sao một câu chuyện thành một con số? | Nhờ một quy tắc. "Không quá $x$" phải là điều ta được phép hỏi (3.1) | Quy tắc thì cố định, chỉ câu chuyện là ngẫu nhiên |
| Quên các câu chuyện đi thì còn lại gì? | Phân phối: bao nhiêu xác suất nằm ở đâu (3.2) | Cùng phân phối không có nghĩa là cùng một số |
| Cái gì giữ tất cả trong một đường? | $F(x)=\mathbb P(X\le x)$ (3.3) | Tại bước nhảy, "trước lúc ấy" và "đến lúc ấy" khác nhau |
| Nếu chỉ có những giá trị rời nhau? | Các cột, cộng từng cột một (3.4) | Có thể có vô hạn cột |
| Nếu không giá trị riêng lẻ nào có xác suất? | Thường thì có hàm mật độ, và xác suất là diện tích (3.5) | Độ cao không phải là xác suất và có thể lớn hơn 1. Đường cong của Cantor không có hàm mật độ |
| Một phép tính làm gì với phân phối? | Lại hỏi $F$: những $x$ nào cho không quá $y$? (3.6) | Đừng quên chỗ kéo dãn và đường về thứ hai |
| Làm ra một số như thế bằng cách nào? | $F^{-1}(U)$, một số ngẫu nhiên đều, đọc ngược (3.7) | Muốn có số thứ hai thì phải quay lại lần nữa |

::: {.verse}
**Điều mà bến đò biết**

| Đưa vào một chuyện, số ra,
| Chẳng ai còn hỏi đó là chuyện chi.
| Đường cong gom góp từng li,
| Càng sang bên phải càng đi lên dần.
|
| Đúng giờ, nhảy một bước chân,
| Mứt dày thì dốc, mỏng gần như ngang.
| Bánh quay, ngón lướt nhẹ sang,
| Từ trong nét vẽ tàu đang ghé vào.
:::

## Cánh cửa tiếp theo

Buổi chiều, người lái đò trở về với một bức thư của viên quản lý cảng. Cảng muốn mua lại chuyến đò trưa của ông. Từ trước đến nay, mỗi khách trả ông một đồng xu, và buổi trưa không ai biết như thế là 0, 1, 2 hay 3 đồng. Từ nay, trưa nào ông cũng sẽ nhận cùng một số tiền, bất kể ai đến, còn những đồng xu thì về cảng. "BAO NHIÊU?" người lái đò hỏi, và ngoài kia một chiếc phao trên mặt nước lắc lư.

"Một," Oliver nói, vì không số khách nào có khả năng cao hơn số 1. Alice bảo rằng số 2 cũng có khả năng đúng bằng thế. Trung vị cũng không giúp được, vì mọi số từ 1 đến 2 đều là trung vị. Trả 1 thì hời cho cảng, trả 2 thì hời cho ông lái đò.

![Hình 4. Các cột của chuyến đò trưa, và một số tiền còn để trống.](figs/04-vi.svg)

Một con số chưa ai biết có thể nhận nhiều giá trị, mỗi giá trị một xác suất. Nếu phải nêu một giá duy nhất cho con số ấy, thì giá nào?
