---
title: Không quá nhiều, không quá ít
form: 2
quote: "Dòng nào ông ấy viết cũng đúng cả. Từ đó chúng tôi chưa bán được cho ông ấy thứ gì."
by: "Người thư ký của nhà buôn dầu"
---

Nhà buôn dầu đã quá quen với những người thắp đèn, và từ lâu ông thôi không hỏi họ một con số chính xác. Tờ đơn đặt hàng của ông chỉ có hai dòng. "Chắc chắn không nhiều hơn ... can." "Chắc chắn không ít hơn ... can." Bên dưới, bằng chữ nhỏ, có ghi là cả hai dòng đều phải đúng.

Bà Tullakarr cần dầu cho một triệu mốc đầu tiên. Trong lúc bà đi tìm kính, Oliver điền luôn tờ đơn. Nhà không thể nhiều hơn mốc, nên cậu viết: không nhiều hơn 1 000 000. Mà ít nhất thì cũng là không có nhà nào, nên cậu viết: không ít hơn 0. Cậu ký tên, và tờ đơn ra bưu điện trước khi có ai kịp đọc lại. Hôm sau có thư trả lời. Nhà buôn cảm ơn, và hẹn sẽ gửi một lượng dầu nằm trong khoảng từ không can đến một triệu can.

![Hình 1. Tờ đơn cho một triệu mốc. Điều Oliver viết là đúng.](figs/01-vi.svg)

::: {.verse}
**Đúng từng chữ**

| Mèo đen có mấy cái đuôi?
| Nhiều hơn âm một, chưa mười vạn đâu.
| Tàu về chẳng sớm thì lâu,
| Chẳng mai thì mốt, năm sau, lúc nào.
|
| Tớ cao chưa tới ngôi sao,
| Cao hơn con kiến đi vào trong hang.
| Lời nào cũng đúng rõ ràng,
| Mà sao chẳng có một hàng cảm ơn?
:::

Một cận là một lời hứa về một phía: con số không vượt quá mức này, hoặc không xuống dưới mức kia. Hứa thật rộng thì chẳng mất gì. Vậy câu hỏi là có thể kéo hai dòng ấy lại gần sự thật đến đâu mà không phải đi đếm nhà. Truyện trước đã cho ta một dụng cụ, đó là số ở giữa $\binom{2n}n$. Ta biết số ấy nhỏ hơn $4^n$ và ít nhất bằng $4^n/(2n)$, và biết trong đó có những số nguyên tố nào. So độ lớn với các số nguyên tố thì được cả hai dòng của tờ đơn.

## Cái nắp trên nửa sau

Trước hết là dòng "không nhiều hơn". Hãy nhìn các nhà giữa mốc 500 và mốc 1000. Tất cả đều có trong số $\binom{1000}{500}$, mỗi nhà một lần. Vậy tích của chúng là ước của số này, nên không thể lớn hơn số này. Mà số này lại nhỏ hơn $4^{500}$. Đó là một cái nắp, và các nhà ở khúc ấy, nhân hết với nhau, phải nằm gọn dưới nắp.

Mà nhà nào ở đây cũng to, đều lớn hơn 500. Giả sử có 112 nhà thì tích lớn hơn $500^{112}$, và số đó đã vượt quá $4^{500}$. Vậy giữa mốc 500 và mốc 1000 có nhiều nhất 111 nhà. Thật ra có 73. Ta không phải ngó vào nhà nào cả.

Muốn chặn trên số lượng của những thứ chưa hề nhìn thấy, người ta làm như thế: tất cả phải nằm vừa trong một cái hộp, cái hộp có cỡ đã biết, và không thứ nào trong hộp là nhỏ.

## Một nửa con đường, rồi lại một nửa

Còn đoạn đường trước mốc 500? Đoạn ấy cũng có nắp. Các nhà từ 250 đến 500 có tích nhỏ hơn $4^{250}$, các nhà từ 125 đến 250 có tích nhỏ hơn $4^{125}$, và ngược dần về đầu đường.

![Hình 2. Con đường được cắt đôi nhiều lần. Mỗi khúc có một cái nắp riêng, và các số mũ của mọi cái nắp cộng lại vẫn dưới 1000. Ở khúc màu xám đầu đường, việc cắt đôi còn tiếp tục.](figs/02-vi.svg)

Nhân tất cả các tích này với nhau thì các số mũ cộng lại: $500+250+125+\dots$ Cộng thêm bao nhiêu số hạng nữa thì tổng vẫn dưới 1000, vì mỗi khúc mới chỉ lấp một nửa chỗ còn trống. Vậy tích của mọi nhà đến mốc 1000 nhỏ hơn $4^{1000}$. Không phải lúc nào cũng chia đôi được cho chẵn, nhưng cẩn thận một chút thì điều này đúng với mọi mốc $n\ge1$:

$$\prod_{p\le n}p<4^n.$$

Dấu ở bên trái là tích theo mọi số nguyên tố đến $n$. Chỗ phải cẩn thận nằm ở phần sau cái khung cuối truyện.

| Mốc $n$ | Tích của mọi nhà đến $n$ | Cái nắp $4^n$ |
|---:|---:|---:|
| 10 | 210 | 1 048 576 |
| 20 | 9 699 690 | $1{,}1\cdot10^{12}$ |
| 30 | 6 469 693 230 | $1{,}2\cdot10^{18}$ |

Cái nắp để hơi cao. Nhưng hai cột lớn lên theo cùng một kiểu: cứ thêm mười mốc thì lại thêm vài chữ số. Ở truyện thứ nhất, ta đặt tại mỗi nhà một quả cân nặng $\log p$. Tổng các quả cân là logarit của tích, nên giờ ta biết tổng ấy luôn dưới $n\log4\approx1{,}39\,n$.

![Hình 3. Cầu thang xanh là tổng các quả cân của mọi nhà đến mốc n. Cầu thang luôn nằm dưới đường thẳng màu cam, là đường của cái nắp.](figs/03-vi.svg)

## Từ quả cân đến số nhà

Bà Tullakarr không cần quả cân, bà cần số nhà. Cái khó là nhà nhỏ thì quả cân nhẹ, dưới nắp nhét được rất nhiều nhà như thế. Nhưng số nhỏ thì làm gì có nhiều. Đến $\sqrt n$ có nhiều nhất $\sqrt n$ nhà, dù mốc nào cũng có nhà đi nữa. Các nhà còn lại đều lớn hơn $\sqrt n$, mà $\log\sqrt n$ bằng một nửa $\log n$, vì $\sqrt n\cdot\sqrt n=n$. Chẳng hạn với một triệu mốc, $\log1\,000\,000\approx13{,}8$ còn $\log1000\approx6{,}9$. Vậy quả cân của những nhà ấy đều nặng hơn $\frac12\log n$. Nếu có $k$ nhà như thế thì cộng các quả cân lại ta được

$$k\cdot\tfrac12\log n<n\log4,\qquad\text{nên}\qquad k<2\log4\cdot\frac n{\log n}.$$

Ở đây ta đã nhân hai vế với 2 rồi chia cho $\log n$. Cộng thêm các nhà nhỏ là xong dòng thứ nhất của tờ đơn:

$$\pi(n)<\sqrt n+2\log4\cdot\frac n{\log n}.$$

Hằng số $2\log4$ xấp xỉ 2,77. Với một triệu mốc, ta được nhiều nhất 201 686 nhà. Oliver thì viết 1 000 000.

## Không ai vác quá 2n

Giờ đến dòng "không ít hơn". Ở đây phải chỉ ra rằng có nhiều nhà, và một cái nắp thì không giúp được. Nhưng vẫn con số cũ giúp được.

Hãy tưởng tượng $\binom{2n}n$ là một kiện hàng nặng vừa chở đến con đường. Các số nguyên tố phải cùng nhau vác, và mỗi số nguyên tố $p$ nhận phần lũy thừa $p^k$ của mình, đúng cái lũy thừa có trong con số. Từ truyện trước ta biết nội quy của đám phu khuân vác: lũy thừa ấy không quá $2n$. Ngay cả số 2 cũng không được vác nhiều hơn ai.

![Hình 4. Kiện hàng khi n = 30. Mười hai phu khuân vác, mỗi người vác một lũy thừa của số nguyên tố mình, và không ai vác quá 60.](figs/04-vi.svg)

Mà kiện hàng thì lớn, ít nhất bằng $4^n/(2n)$. Không ai vác được quá $2n$ thì phải có đông người. Số người vác không nhiều hơn số nhà đến mốc $2n$, tức là $\pi(2n)$. Vậy

$$\frac{4^n}{2n}\le\binom{2n}n\le(2n)^{\pi(2n)}.$$

Với $2n=1000$, kiện hàng nặng hơn $10^{298}$ một chút. Mỗi người vác nhiều nhất $1000=10^3$, nên 99 người vác nhiều nhất $10^{297}$, chưa đủ. Phải có ít nhất 100 người. Với $n$ bất kỳ thì logarit làm phép tính ấy giúp ta. Đặt $x=2n$, khi đó $4^n=2^x$, rồi nhân hai đầu của dòng trên với $x$. Ta được $2^x\le x^{\pi(x)+1}$, và logarit của hai vế là $x\log2$ và $(\pi(x)+1)\log x$. Với $x=1000$, điều này nói rằng $693{,}1$ không quá $6{,}908$ lần $\pi(x)+1$. Vậy $\pi(x)+1$ ít nhất là $100{,}3$, còn $\pi(x)$ ít nhất là $99{,}3$, tức là 100. Với mọi $x$ chẵn cũng làm y như thế:

$$\pi(x)\ge\log2\cdot\frac x{\log x}-1.$$

Nếu lũy thừa không bị giới hạn thì hỏng ở đâu? Khi ấy một mình số 2 vác được tất cả, kiện hàng nào cũng chỉ cần một nhà.

## Hai hàng rào

Bây giờ điền được tờ đơn rồi, và hai dòng có cùng một dáng: một hằng số nhân với $x/\log x$, cộng trừ chút ít.

| Số mốc $x$ | Chắc chắn không ít hơn | Số nhà | Chắc chắn không nhiều hơn |
|---:|---:|---:|---:|
| 100 | 15 | 25 | 70 |
| 1000 | 100 | 168 | 432 |
| 1 000 000 | 50 171 | 78 498 | 201 686 |

![Hình 5. Số nhà đến mốc x đi giữa hai hàng rào.](figs/05-vi.svg)

Cột ở giữa là kết quả Alice đếm ở truyện thứ nhất, và hai hàng rào được dựng mà không cần đến cột ấy. Bà Tullakarr gửi cho nhà buôn hai hàng rào ở dòng cuối. Ông viết thư trả lời rằng ba mươi năm nay đây là tờ đơn đầu tiên cho ông biết thêm được điều gì.

Hai hàng rào cho biết nhiều hơn là hai con số. Ở truyện thứ nhất, nhìn bảng, Alice thấy có chừng $x/\log x$ nhà. Nhưng bảng nào rồi cũng hết, còn hai hàng rào thì đúng với mọi mốc, nên $x/\log x$ là thước đo đúng cho cả con đường. Chẳng hạn, tỉ lệ mốc có nhà dần về 0. Đem hàng rào trên chia cho $x$ thì được $1/\sqrt x+2\log4/\log x$, và cả hai phần đều nhỏ tùy ý khi $x$ đủ lớn. Đồng thời hàng rào dưới lại lớn lên không có giới hạn. Vậy nhà không bao giờ hết, nhưng chiếm một phần ngày càng nhỏ trong các mốc.

![Hình 6. Tỉ lệ mốc có nhà, từ một trăm mốc đến một triệu triệu mốc, nằm giữa hai hàng rào. Tỉ lệ ấy giảm dần về 0, nhưng chậm.](figs/06-vi.svg)

Thế hai hàng rào không nói điều gì? Không có chỗ nào nói rằng số nhà chia cho $x/\log x$ sẽ dần ổn định. Một người mộng du đi giữa hai hàng rào thì không lạc khỏi đường, nhưng rất có thể cứ tạt từ bên này sang bên kia cho đến ngày tận thế. Còn chuyện người ấy tiến dần về một vạch nhất định lại là một định lý khác, khó hơn nhiều. Ta sẽ gặp lại người ấy ở cuối chương.

## Con đường đã đi

![Hình 7. Một con số cho cả hai dòng của tờ đơn.](figs/07-vi.svg)

Mặt sau lá thư của nhà buôn còn trống, và Alice dùng luôn:

::: {.verse}
**Hai hàng rào**

| Nửa sau đường có nắp,
| Bốn mũ $n$, đậy vừa.
| Nhà mà đông quá mức
| Nắp đã bật từ xưa.
|
| Cắt đôi, rồi cắt nữa,
| Mỗi khúc một nắp con.
| Cộng bao nhiêu số mũ
| Chưa vượt hai $n$ tròn.
|
| Mỗi nhà vác có hạn,
| Hai $n$ là oằn lưng.
| Kiện hàng to đến thế
| Phải nhiều nhà vác chung.
|
| Hai hàng rào, hai phía,
| Chạy suốt cả dặm trường.
| Cùng $x$ chia log $x$,
| Hai hằng số, hai đường.
:::

Nhà buôn hài lòng. Nhưng dầu chưa phải là thứ duy nhất bà Tullakarr phải mang theo. Đêm đêm bà xách một chiếc đèn lồng đi từ ngọn đèn này sang ngọn đèn kia, và chiếc đèn lồng chẳng quan tâm đến mốc một triệu có bao nhiêu nhà. Điều cần biết là nhà kế tiếp còn cách bao xa. Có phải lúc nào cũng gặp một ngọn đèn trước khi đèn lồng tắt không?

## Bí mật toán học

> **Chặn trên của tích:** với mọi số nguyên $n\ge1$, $\ \displaystyle\prod_{p\le n}p<4^n$, nên $\theta(n)<n\log4$.
>
> **Bất đẳng thức Chebyshev:** với mọi số nguyên $n\ge2$,
>
> $$\frac{\log2}2\cdot\frac n{\log n}\le\pi(n)<4\cdot\frac n{\log n}.$$
>
> Từ đó suy ra $\pi(n)/n\to0$. Không suy ra được rằng $\pi(n)\big/\dfrac n{\log n}$ có giới hạn.

Cách đọc các ký hiệu: $\pi(n)$ là số các số nguyên tố không vượt quá $n$, còn $\theta(n)$ là tổng logarit của chúng, như ở truyện 10.1. Hai vế là một cận dưới và một cận trên. Hằng số trong khung rộng rãi hơn trong truyện, đổi lại không có phần cộng trừ. Ở phía trên, $\sqrt n$ nhỏ hơn $0{,}74\cdot\frac n{\log n}$ với mọi $n\ge2$, và $2\log4+0{,}74$ nhỏ hơn 4. Ở phía dưới, một nửa số hạng chính đã đủ bù cho $-1$ khi $n$ từ 8 trở lên, còn các trường hợp nhỏ hơn thì thử bằng tay. Với $n$ lẻ, ta lấy số chẵn đứng ngay trước.

Còn chỗ phải cẩn thận của tích thì như sau. Ta đi từ $n$ nhỏ lên $n$ lớn, tức là quy nạp. Với $n=1$ và $n=2$ thì đó là $1<4$ và $2<16$. Số chẵn $n>2$ không là số nguyên tố, nên tích vẫn như ở $n-1$. Với số lẻ $n=2m+1$, xét số $\binom{2m+1}m$. Trong hàng của mình, số ấy xuất hiện hai lần, mà tổng cả hàng là $2\cdot4^m$, nên số ấy không quá $4^m$. Mọi số nguyên tố từ $m+2$ đến $2m+1$ đều có trong đó, vẫn với lý do cũ: chúng có trên tử mà không có dưới mẫu. Các số nguyên tố đến $m+1$ có tích nhỏ hơn $4^{m+1}$, vì chỗ ấy ta đã đi qua rồi. Gộp lại, tích nhỏ hơn $4^m\cdot4^{m+1}=4^n$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chặn trên bằng một cái hộp | Cái nắp cỡ $4^n$ trên những ngôi nhà to | Chỉ ra rằng không có quá nhiều |
| Cắt đôi nhiều lần | Những cái nắp cho 500, 250, 125, ... | Đi từ nửa đường ra cả con đường |
| Chặn dưới bằng kiện hàng | Phu khuân vác không vác quá $2n$ | Chỉ ra rằng phải có nhiều |
| Hai hàng rào | Tờ đơn có hai dòng đều đúng | Biết cỡ của con số mà không cần đếm |
| Tỉ lệ dần về 0 | Nhà lạc lõng giữa các mốc trống | Thấy số nguyên tố thưa dần về lâu dài |

## Thử nghĩ xem

1. Vì sao để chặn trên, ta cần các số nguyên tố giữa $n$ và $2n$ là số lớn? Nếu chỉ đậy nắp lên các số nhỏ thì hỏng ở đâu?
2. Hàng rào dưới lớn lên không có giới hạn. Điều đó chứng minh lại định lý cũ nào?
3. Giả sử có người tìm được một số có đúng các số nguyên tố như $\binom{2n}n$ và cũng lớn như thế, nhưng mỗi phu khuân vác được mang tới $(2n)^2$. Hàng rào dưới sẽ ra sao?

::: {.answers}
**Lời giải.** 1. Biết độ lớn của tích thì chỉ suy ra được số thừa số nếu thừa số nào cũng lớn hơn một mức đã biết. Dưới cùng một cái nắp có thể chứa rất nhiều thừa số nhỏ. Vì vậy các số nguyên tố đến $\sqrt n$ được đếm riêng, bằng một nhận xét đơn giản: có không quá $\sqrt n$ số như thế. 2. Định lý nói rằng có vô hạn số nguyên tố. Ở đây còn biết thêm đến mỗi mốc có ít nhất bao nhiêu. 3. Mỗi người vác được số dài gấp đôi, nên chỉ cần một nửa số người. Hàng rào giữ nguyên dáng, còn hằng số giảm một nửa.
:::

## Ghi chú lịch sử

**Một cặp hàng rào sát hơn.** Pafnuty Chebyshev viết về số nguyên tố vào khoảng năm 1850, và bài khảo cứu dài của ông in trên một tạp chí Pháp năm 1852. Ông không dùng $\binom{2n}n$ mà dùng một phân số lớn hơn gồm các giai thừa, trên tử có $30n$. Nhờ vậy hai hàng rào của ông sát nhau hơn nhiều so với hàng rào của chúng ta. Với tổng các quả cân $\psi(x)$, hai hằng số của ông là $0{,}921$ và $1{,}106$. Ông còn chứng minh: nếu số nhà chia cho $x/\log x$ có giới hạn thì giới hạn ấy là 1. Còn có giới hạn hay không thì ông không chứng minh được. Điều này được chứng minh năm 1896, hai năm sau khi ông mất. Người mộng du giữa hai hàng rào phải đợi lâu đến thế mới có vạch của mình.

*Nguồn: P. Tchebichef, "Mémoire sur les nombres premiers", Journal de mathématiques pures et appliquées 17, 1852 (Numdam), và J. J. O'Connor và E. F. Robertson, "Pafnuty Lvovich Chebyshev", MacTutor.*
