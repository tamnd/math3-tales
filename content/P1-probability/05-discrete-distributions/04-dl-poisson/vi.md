---
title: Quy luật của những điều hiếm
form: 2
quote: "Cả đời tôi mới viết cho vua có một lần. Ai ngờ đúng hôm ấy thiên hạ cũng viết."
by: "Chủ nhân của cây lê"
---

"Kính thưa Đức vua, cây lê nhà hàng xóm ngả sang bên này hàng rào, xin Ngài cho biết lê ấy là của ai."

"Kính thưa Đức vua, hôm thứ Ba Ngài đội vương miện lệch."

"Kính thưa Đức vua, xin Ngài ra lệnh cho hôm nay là Chủ nhật."

Ba bức thư ấy đến vào một buổi sáng, khi vương miện lại treo sẵn trên móc. Ai làm vua ngày nào thì đọc thư của ngày ấy và cố trả lời cho phải. Trong lúc chờ vua đến, mỗi bức thư được treo lên một cái móc riêng, bên cạnh vương miện. Nhà rút thăm có ba cái móc để làm việc này. Có sáng hai cái bỏ không. Có sáng mấy bức thư đến sau phải nằm dưới sàn, và mèo Euclid, vốn mê giấy ấm, ngồi lên đó cho tới trưa.

Bà thư ký giữ bình đã ghi sổ nhiều năm nay. Thị trấn có 500 người, và sáng nào mỗi người cũng viết thư cho vua với xác suất $\frac1{200}$. "Vậy trung bình có $\frac{500}{200}=2{,}5$ bức thư," Oliver nói. "Tức là mỗi sáng có hai hoặc ba bức. Ba cái móc là đủ, tớ đem việc rửa bát ra đánh cuộc."

Bà thư ký nhìn con mèo, rồi nhìn đồng hồ. Vẫn chưa đến bữa trưa.

![Hình 1. Một buổi sáng có năm bức thư mà chỉ có ba cái móc. Euclid đã nhận trông phần còn lại.](figs/01-vi.svg)

## Những nơi có cùng trung bình

Trước hết là mô hình. Mỗi người trong số 500 người hoặc viết hoặc không, xác suất có thư là $\frac1{200}$. Ta giả thiết không ai hỏi ý người khác trước khi viết, vậy là có 500 phép thử độc lập. Khi đó số bức thư có phân phối nhị thức $\operatorname{Bin}(500,\frac1{200})$. Như thế là đúng, nhưng tính thì chẳng sướng gì. Chỉ riêng trường hợp ba bức thư đã phải cần đến $\binom{500}3$ và một lũy thừa có số mũ 497.

Alice có ý khác. Ta hãy thử với những nơi nhỏ hơn trước, nhưng vẫn giữ trung bình là 2,5. Ở một xóm 10 người, mỗi người viết với xác suất $\frac14$, ở một làng 50 người thì là $\frac1{20}$. Tiện tay, ta thêm cả một thành phố 5000 người với xác suất $\frac1{2000}$. Bảng dưới đây cho biết 1000 buổi sáng sẽ được chia ra sao nếu mọi việc đúng theo các xác suất.

| Số thư | 10 người | 50 người | 500 người | 5000 người |
|---:|---:|---:|---:|---:|
| 0 | 56,3 | 76,9 | 81,6 | 82,0 |
| 1 | 187,7 | 202,5 | 205,0 | 205,2 |
| 2 | 281,6 | 261,1 | 257,0 | 256,6 |
| 3 | 250,3 | 219,9 | 214,4 | 213,8 |
| 4 | 146,0 | 136,0 | 133,8 | 133,6 |
| 5 | 58,4 | 65,8 | 66,7 | 66,8 |
| 6 | 16,2 | 26,0 | 27,7 | 27,8 |
| 7 | 3,1 | 8,6 | 9,8 | 9,9 |

Hãy đọc từ trái sang phải. Lúc đầu các con số còn chạy, sau đó chúng chỉ rung rinh, và giữa hai cột cuối thì hầu như chẳng có gì xảy ra nữa. Thành phố đông gấp mười thị trấn của ta, mỗi người ở đó viết thưa hơn mười lần, và bà thư ký của thành phố sẽ cần đúng chừng ấy cái móc.

![Hình 2. Xác suất với 10, 50 và 500 người, trung bình đều là 2,5. Các vạch đen giống hệt nhau trong cả ba hình và đánh dấu nơi các cột đang tiến đến.](figs/02-vi.svg)

Vậy dường như có một cột cuối cùng mà mọi nơi đều tiến về. Cột ấy không còn biết có bao nhiêu người, cũng không còn biết họ viết thưa đến đâu. Trong cột chỉ còn giữ lại một con số, là trung bình. Người ta thường gọi trung bình này là $\lambda$, một chữ cái Hy Lạp, đọc là "lam-đa". Phân phối ở cột cuối cùng là **phân phối Poisson**, ký hiệu $\operatorname{Poisson}(\lambda)$, mang tên nhà toán học Pháp Siméon Denis Poisson. Bây giờ ta phải đi tìm nó.

## Một buổi sáng không có thư

Ta bắt đầu từ dòng đầu tiên. Không có thư nào nghĩa là cả $n$ người đều không viết. Nếu trung bình là $\lambda$ thì mỗi người viết với xác suất $\frac\lambda n$, và xác suất của một buổi sáng không thư là

$$\Bigl(1-\frac\lambda n\Bigr)^n$$

Có hai sức kéo ngược nhau trên con số này. Càng đông người thì càng nhiều thừa số, và tích nhỏ đi. Nhưng mỗi thừa số lại càng gần 1, và tích lớn lên. Ta đã gặp cuộc giằng co ấy trong quyển N1, khi tiền lãi được trả thành từng khoản ngày càng nhỏ, và kết cục là hòa: con số tiến tới $e^{-\lambda}$, với $e\approx2{,}718$. Với những bức thư, đó là $e^{-2{,}5}\approx0{,}0821$. Trong 1000 buổi sáng, khoảng 82 buổi vua chẳng có gì để đọc.

![Hình 3. Xác suất của một buổi sáng không thư, khi số người đông dần mà trung bình vẫn là 2,5. Các điểm leo dần tới đường nét đứt.](figs/03-vi.svg)

## Mỗi bậc một thừa số

Giờ ta leo cầu thang, như trong truyện đầu của chương. Từ $k-1$ bức thư làm sao lên được $k$? Phải có thêm một người viết, và còn $n-k+1$ người chưa viết. Làm như vậy, mỗi nhóm $k$ người viết được tạo ra $k$ lần, mỗi lần từ một người trong nhóm. Đồng thời một thừa số $1-p$ được đổi thành $p$. Vậy xác suất được nhân với

$$\frac{n-k+1}{k}\cdot\frac{p}{1-p}$$

Với 500 người và bức thư đầu tiên, số ấy là $\frac{500}{199}\approx2{,}513$. Bây giờ cho thị trấn đông dần, với $p=\frac\lambda n$. Khi đó $n-k+1$ người gần như là $n$ người, $1-p$ gần bằng 1, còn $n\cdot p$ là $\lambda$. Thừa số tiến tới

$$\frac\lambda k$$

Tất cả chỉ có thế. Dòng đầu là $e^{-\lambda}$, và bậc lên dòng $k$ là phép nhân với $\frac\lambda k$. Với những bức thư, ta nhân với $\frac{2{,}5}1$, rồi $\frac{2{,}5}2$, rồi $\frac{2{,}5}3$, và cả bảng của bà thư ký viết vừa lên mặt sau một con tem.

| Số thư | Thừa số của bậc | Xác suất | Chừng ấy thư hoặc ít hơn |
|---:|---:|---:|---:|
| 0 | | 0,0821 | 0,0821 |
| 1 | 2,500 | 0,2052 | 0,2873 |
| 2 | 1,250 | 0,2565 | 0,5438 |
| 3 | 0,833 | 0,2138 | 0,7576 |
| 4 | 0,625 | 0,1336 | 0,8912 |
| 5 | 0,500 | 0,0668 | 0,9580 |
| 6 | 0,417 | 0,0278 | 0,9858 |
| 7 | 0,357 | 0,0099 | 0,9958 |
| 8 | 0,313 | 0,0031 | 0,9989 |

Sau $k$ bậc, trên tử có $k$ thừa số $\lambda$, dưới mẫu là $1\cdot2\cdots k=k!$. Vậy

$$\mathbb{P}(X=k)=e^{-\lambda}\,\frac{\lambda^k}{k!}$$

![Hình 4. Cái bảng vẽ thành cầu thang. Mỗi mũi tên mang một thừa số. Chừng nào thừa số còn lớn hơn 1, các cột còn cao lên.](figs/04-vi.svg)

Còn mấy cái móc? Ba cái móc là đủ với xác suất 0,7576. Cứ khoảng bốn buổi sáng lại có một buổi thư nằm dưới sàn, và Oliver phải rửa bát. Trung bình 2,5 thì đúng. Nhưng trong 100 buổi sáng chỉ có 47 buổi có hai hoặc ba bức thư, những buổi khác thì ít hơn hoặc nhiều hơn. Với sáu cái móc, khoảng 14 buổi trong 1000 buổi là thiếu. Với tám cái thì khoảng một buổi.

::: {.verse}
**Mặt sau con tem**

| Năm trăm người ở quanh đây,
| Lâu lâu mới có một ngày viết thư.
| Đừng tra tên tuổi riêng tư,
| Giữ trung bình lại, coi như đủ người.
:::

## Cộng lại có đủ không?

Phân phối mới có một dòng cho mỗi số tự nhiên, và không có dòng cuối cùng. Vì vậy phải thử xem tất cả các xác suất cộng lại có bằng 1 không. Bỏ thừa số chung $e^{-\lambda}$ ra, các dòng là $1$, $\lambda$, $\frac{\lambda^2}{2!}$, $\frac{\lambda^3}{3!}$, và cứ tiếp tục như vậy. Đó là chuỗi của hàm số $e^\lambda$ mà ta đã biết trong quyển N1. Và $e^{-\lambda}\cdot e^\lambda=1$.

Trung bình đáng ra phải là $\lambda$, nhưng ta đã dựng phân phối này bằng giới hạn, nên cẩn thận thì cứ thử lại. Muốn có trung bình, ta nhân mỗi xác suất với số thư của dòng ấy. Mà dòng $k$ được làm ra từ dòng trước nhờ thừa số $\frac\lambda k$. Nhân với $k$ thì chữ $k$ dưới mẫu biến mất:

$$k\cdot\mathbb{P}(X=k)=\lambda\cdot\mathbb{P}(X=k-1)$$

Bên trái là các phần của trung bình. Bên phải là chính bảng cũ, dời đi một dòng và nhân với $\lambda$. Bảng cũ cộng lại bằng 1. Vậy trung bình là $\lambda$.

![Hình 5. Bên trên là các xác suất. Bên dưới, mỗi xác suất được nhân với số thư của nó, và ta gặp lại đúng hàng cột ấy, dời sang một chỗ và cao gấp 2,5 lần.](figs/05-vi.svg)

Cũng theo cách ấy, dời bảng đi hai dòng thì tìm được phương sai, và phương sai cũng bằng $\lambda$. Ở đây trung bình và phương sai là cùng một số. Nhờ dấu hiệu đó mà nhận ra phân phối này, hay nói cho đúng hơn, mà biết khi nào không phải là phân phối này. Với những bức thư, độ lệch chuẩn là $\sqrt{2{,}5}\approx1{,}58$.

![Hình 6. Phân phối này với trung bình 1; 2,5 và 10. Trung bình càng lớn thì các cột càng trải rộng, và hai bên càng cân nhau.](figs/06-vi.svg)

## Điều mà cột cuối cùng không biết

Thị trấn của ta có 500 người chứ không phải vô số người. Bảng của bà thư ký sai bao nhiêu? Ta lấy độ chênh ở mọi dòng giữa $\operatorname{Bin}(500,\frac1{200})$ và $\operatorname{Poisson}(2{,}5)$, cộng lại rồi chia đôi, được khoảng 0,0013. Hỏi bất cứ điều gì về số thư, hai câu trả lời cũng không chênh nhau quá con số ấy. Có một chặn trên luôn đúng và dễ nhớ: độ chênh này không vượt quá $np^2$, ở đây là 0,0125. Người chứng minh điều đó là nhà toán học Lucien Le Cam, và ta tạm tin ông.

Chặn trên ấy cũng cho biết khi nào cái bảng thành vô dụng. Với xóm nhỏ có $p=\frac14$, chặn trên là 0,625. Xác suất của từng người phải nhỏ. Nhân tiện, các xác suất không nhất thiết phải bằng nhau. Người này viết nhiều, người kia viết ít cũng được, miễn là xác suất nào cũng nhỏ.

Có một điều cần thiết hơn nhiều. Giả sử các phố bắt đầu rủ nhau viết: mỗi sáng, hoặc cả mười người của một phố cùng viết, hoặc không ai viết, và mỗi phố viết với xác suất $\frac1{200}$. Từng người vẫn viết với xác suất $\frac1{200}$, và trung bình vẫn là 2,5.

| Số thư trong buổi sáng | 0 | 10 | 20 | 30 |
|---|---:|---:|---:|---:|
| Xác suất, nếu cả phố cùng viết | 0,778 | 0,196 | 0,024 | 0,002 |

![Hình 7. Cùng một trung bình, một bên là từng người viết riêng, một bên là cả phố cùng viết.](figs/07-vi.svg)

Phần lớn các buổi sáng mọi cái móc đều trống, còn trong 100 buổi thì có 22 buổi mà tám cái móc cũng không đủ. Phương sai bây giờ khoảng 24,9, chẳng còn dính dáng gì đến 2,5. Vậy là chỉ còn lại trung bình thật, nhưng là còn lại sau rất nhiều phép thử độc lập, mỗi phép thử có xác suất nhỏ.

Bà thư ký đóng sáu cái móc, hai hàng, mỗi hàng ba cái. Rồi bà ngồi xuống, vì lúc ấy đã qua bữa trưa, và tự tay viết một bức thư. "Kính thưa Đức vua, cứ chừng bảy mươi buổi sáng thì có một buổi tôi cần cái móc thứ bảy. Tôi sẽ không xin đâu. Con mèo đã quen chỗ ngồi của mình rồi."

## Con đường đã đi

![Hình 8. Các bước của truyện này, từ 500 người đến một con số.](figs/08-vi.svg)

::: {.verse}
**Một con số**

| Sáng không thư là gốc,
| Theo bậc thang mà lên:
| Trung bình chia một, hai,
| Chia ba, rồi nhân thêm.
|
| Lúc đầu cột còn lớn,
| Qua trung bình thấp dần.
| Bao nhiêu người ở đó,
| Bảng chẳng nhớ một phân.
:::

Mấy hôm sau, vương miện cuối cùng cũng về phố Đèn Lồng. Cụ già nhất trong mười người được làm vua, còn Alice và Oliver trộn nho khô vào bánh. Sáng hôm sau nữa, trong nhà rút thăm treo đúng một bức thư, và là một bức thư giận dữ. "Kính thưa Đức vua, miếng bánh vương miện của cháu không có lấy một quả nho. Miếng của chị cháu có năm quả. Phố Đèn Lồng không ai biết đếm hay sao?" Quả nho không có tên, cũng chẳng viết thư bao giờ. Một chiếc bánh có theo cùng phân phối ấy được không?

## Bí mật toán học

> **Phân phối Poisson.** Cho $\lambda>0$. Biến ngẫu nhiên $X$ có phân phối $\operatorname{Poisson}(\lambda)$ nếu với $k=0,1,2,\dots$
>
> $$\mathbb{P}(X=k)=e^{-\lambda}\,\frac{\lambda^k}{k!}$$
>
> Các xác suất này có tổng bằng 1, và $\mathbb{E}[X]=\operatorname{Var}(X)=\lambda$.
>
> **Quy luật của những điều hiếm.** Giả sử $X_n$ có phân phối $\operatorname{Bin}(n,p_n)$, và $np_n$ tiến tới $\lambda>0$ khi $n$ tăng. Khi đó với mỗi $k$ cố định
>
> $$\lim_{n\to\infty}\mathbb{P}(X_n=k)=e^{-\lambda}\,\frac{\lambda^k}{k!}$$
>
> **Gần đúng đến đâu (Le Cam).** Với mọi $n$, mọi $p$ và mọi tập hợp $A$ các số tự nhiên, xác suất của $A$ theo $\operatorname{Bin}(n,p)$ và theo $\operatorname{Poisson}(np)$ chênh nhau không quá $np^2$.

Cách đọc các ký hiệu: $k!$ là $1\cdot2\cdots k$, và $0!=1$. $\lim$ là giá trị mà ta tới gần bao nhiêu cũng được. Chứng minh đã có trong truyện: dòng đầu tiến tới $e^{-\lambda}$, và mỗi bậc tiến tới $\frac\lambda k$. Với $k$ cố định thì chỉ có hữu hạn bậc, nên được phép nhân các giới hạn với nhau. Ta đã tính với đúng $p_n=\frac\lambda n$, còn cuốn cẩm nang chứng minh rằng chỉ cần $np_n\to\lambda$ là đủ. Chặn trên của Le Cam thì ta tạm tin.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân phối Poisson | Thư của rất nhiều người, ai cũng ít khi viết | Đếm những việc hiếm khi chỉ biết trung bình |
| Dòng đầu $e^{-\lambda}$ | Buổi sáng các móc đều trống | Xác suất để không có gì xảy ra |
| Thừa số $\frac\lambda k$ | Cầu thang với $\frac{2{,}5}1$, $\frac{2{,}5}2$, $\frac{2{,}5}3$ | Viết ra cả bảng mà không cần lũy thừa lớn |
| Trung bình = phương sai = $\lambda$ | Cái bảng dời đi một dòng | Thử xem một số đếm có thể thuộc loại này không |
| Độc lập, và từng xác suất nhỏ | Cả phố cùng viết là hỏng | Biết khi nào không được dùng phân phối này |

## Thử nghĩ xem

1. Mỗi trang của một cuốn sách có trung bình 2 lỗi in, và số lỗi có phân phối Poisson. Xác suất để một trang không có lỗi nào là bao nhiêu? Để một trang có ít nhất hai lỗi thì sao?
2. Với trung bình $\lambda=3$, có hai con số cùng đứng đầu. Đó là hai số nào, và nhìn vào các thừa số làm sao thấy được?
3. Trong một khách sạn, khách rất ít khi phàn nàn, nhưng hễ mất nước nóng thì tất cả đều phàn nàn. Số lời phàn nàn trong một ngày có hợp với phân phối Poisson không?

::: {.answers}
**Lời giải.** 1. Không có lỗi: $e^{-2}\approx0{,}135$. Đúng một lỗi có xác suất $2e^{-2}$, nên ít nhất hai lỗi là $1-3e^{-2}\approx0{,}594$. 2. Thừa số của bậc lên $k$ là $\frac3k$, và với $k=3$ thì thừa số đúng bằng 1. Vậy 2 và 3 có cùng xác suất, khoảng 0,224. Trước đó các thừa số lớn hơn 1, sau đó thì nhỏ hơn. 3. Không. Khách không quyết định độc lập với nhau, vì mất nước là mất của tất cả. Riêng số ngày mất nước thì có thể hợp, nếu xét nhiều ngày và mỗi ngày có xác suất nhỏ.
:::

## Ghi chú lịch sử

**Một phân phối được tìm ra nhiều lần.** Poisson công bố giới hạn này trong một bài năm 1830 về số bé gái và bé trai chào đời, rồi in lại năm 1837 trong cuốn sách về các phán quyết của tòa án. Ông không bàn đến tính chất hay công dụng của phân phối này. Trước đó, ngay từ năm 1712, Abraham de Moivre đã tới rất gần. Ở nước Anh đầu thế kỷ hai mươi, phân phối này ít được biết đến, tới mức một người ký tên "Student" lại tìm ra một lần nữa vào năm 1907, trong một bài về việc đếm tế bào.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (P)", MacTutor.*

**Một bảng số buồn mà khớp.** Năm 1898, Ladislaus von Bortkiewicz xuất bản một cuốn sách mỏng nhan đề "Quy luật của các số nhỏ". Một bảng trong sách đếm số quân nhân Phổ chết vì bị ngựa đá, trong mười quân đoàn suốt hai mươi năm. Đó là 200 bản báo cáo, mỗi bản của một quân đoàn trong một năm, tổng cộng 122 người chết, trung bình 0,61. Có 109 bản không có ai chết, 65 bản có một, 22 bản có hai, 3 bản có ba và một bản có bốn. Phân phối Poisson với trung bình ấy cho 108,7; 66,3; 20,2; 4,1 và 0,6.

*Nguồn: L. von Bortkiewicz, "Das Gesetz der kleinen Zahlen", Teubner, Leipzig 1898, mục 12.*
