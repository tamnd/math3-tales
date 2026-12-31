---
title: Ngay trên mép sáng
form: 2
quote: "Tôi mua vé ngồi ghế cuối. Chấm sáng cứ nhảy lên nhảy xuống, còn ông bên cạnh thì gật đầu theo đến tận giờ đóng cửa."
by: "Một vị khách ngồi trên vạch sơn trắng"
---

Hết giờ mở cửa, trong xưởng thừng có hai chiếc ghế đặt trên đường vạch. Một chiếc ở dưới đèn, tại vạch $0$. Chiếc kia đứng ngay trên vạch sơn trắng bên phải, tại vạch $1$, hai chân trong vòng sáng, hai chân ở ngoài.

Trên các sợi bấc là những nhãn $0,1,-\frac12,\frac13,-\frac14,\ldots$. Đây là đèn diện tích của $\frac1{1+x}$, vì đường cong này có đèn $1-x+x^2-\cdots$, và diện tích của các phần góp là $x,-\frac{x^2}2,\frac{x^3}3$ và cứ thế. Vậy trong vòng sáng, độ cao ở vạch $x$ là diện tích dưới $\frac1{1+x}$ từ $0$ đến $x$. Bác giữ đèn muốn biết ngay trên vạch sơn thì đọc được gì.

Oliver nhận chiếc ghế ở mép. Cậu tắt hết bấc rồi thắp lại từng sợi một. Alice giữ một ngọn đèn thứ hai cùng loại, mọi sợi đều cháy, và từ ghế của mình cô đi chậm rãi về phía vạch sơn.

## Một người ngồi, một người đi

Chấm sáng của Oliver nhảy. Sau mỗi sợi bấc cậu đọc độ cao, tức tổng của mọi phần góp cho đến lúc ấy. Ở vạch $1$, phần góp chính là nhãn. Cậu gọi các số đọc được là $s_0,s_1,s_2,\ldots$. Chấm sáng lần lượt lên rồi xuống, bước nhảy sau luôn nhỏ hơn bước trước. Các bước nhảy lại nhỏ dần về $0$, nên chấm sáng sẽ đứng yên, như một chương trước đã chứng minh. Alice thì chẳng phải đợi gì. Cô dừng ở vạch nào, mọi sợi bấc cũng đang cháy, và cô đọc được một số.

| Oliver, sau sợi số | Tổng của cậu | Alice, ở vạch | Độ cao của cô |
|---:|---:|---:|---:|
| 1 | 1,0000 | 0,5 | 0,4055 |
| 2 | 0,5000 | 0,9 | 0,6419 |
| 3 | 0,8333 | 0,99 | 0,6881 |
| 100 | 0,6882 | 0,999 | 0,6926 |

Cả hai có vẻ cùng tiến về $0{,}693\ldots$. Nhưng việc họ làm khác hẳn nhau. Oliver không rời khỏi mép, và không lúc nào có đủ mọi sợi bấc. Alice lúc nào cũng đủ mọi sợi, và không bao giờ tới mép. Dây thừng của một câu chuyện trước cũng không giúp được. Dây chỉ buộc được ở trong vòng sáng, mà giữa sợi dây và vạch sơn lúc nào cũng còn những vạch dây không với tới.

![Hình 1. Chấm sáng của Oliver nhảy tại mép, còn Alice đi dọc đường cong tới đó. Cả hai tiến về cùng một độ cao. Nửa bên phải là chuyện xảy ra ngay tại vạch 1, thêm từng sợi bấc một.](figs/01-vi.svg)

## Độ cao của Alice ghép từ các tổng của Oliver

Hãy viết độ cao của Alice bằng những số Oliver đọc được. Mỗi nhãn là hiệu của hai tổng, $c_n=s_n-s_{n-1}$. Chẳng hạn tổng $s_3$ chỉ có mặt trong hai phần góp. Trong $c_3x^3$ nó mang dấu cộng, trong $c_4x^4$ nó mang dấu trừ. Gộp lại được

$$s_3x^3-s_3x^4=(1-x)\,x^3\,s_3.$$

Với mọi tổng khác cũng thế. Chỉ có tổng cuối cùng là chưa đủ cặp. Nếu dừng sau sợi số $N$ thì $s_N$ có mặt trong $c_Nx^N$ mà không có mặt trong phần góp nào về sau, nên còn lẻ ra một mẩu $s_Nx^{N+1}$. Mẩu ấy tiến về $0$: các tổng nằm giữa hai mức cố định, còn $x^{N+1}$ thì nhỏ dần. Vậy trong vòng sáng, với các vạch từ $0$ đến $1$,

$$f(x)=(1-x)\left(s_0+s_1x+s_2x^2+s_3x^3+\cdots\right).$$

Hãy nhìn các số $1-x$, $(1-x)x$, $(1-x)x^2$ và cứ thế. Không số nào âm, và cộng tất cả lại được $(1-x)\cdot\frac1{1-x}=1$. Vậy độ cao của Alice là trung bình của tất cả các tổng của Oliver, mỗi tổng có một trọng số. Ở vạch $0{,}5$ các trọng số là $\frac12,\frac14,\frac18,\ldots$, và trung bình ấy bắt đầu bằng

$$\tfrac12\cdot0+\tfrac14\cdot1+\tfrac18\cdot0{,}5+\tfrac1{16}\cdot0{,}8333+\cdots$$

Sau sáu tổng, ta có $0{,}3951$, đang trên đường tới $0{,}4055$.

![Hình 2. Trọng số của các tổng ở vạch 0,5 và ở vạch 0,9. Các tổng số 0 đến 9 màu xanh, các tổng về sau màu cam. Các cột bên phải được vẽ cao gấp năm lần.](figs/02-vi.svg)

## Các tổng đầu nhạt dần

Bây giờ Alice đi tiếp. Trọng số đầu tiên là $1-x$, mà gần mép thì số này gần như bằng không. Mười tổng đầu cộng lại nặng bao nhiêu? Các trọng số của chúng có tổng là $1-x^{10}$.

| Alice ở vạch | Trọng số của mười tổng đầu | Của mọi tổng về sau |
|---:|---:|---:|
| 0,5 | 99,9 % | 0,1 % |
| 0,9 | 65,1 % | 34,9 % |
| 0,99 | 9,6 % | 90,4 % |
| 0,999 | 1,0 % | 99,0 % |

Ở vạch $0{,}5$, mười tổng đầu quyết định gần như tất cả. Ở vạch $0{,}999$, chúng chỉ còn nặng một phần trăm, và gần như cả trọng số dồn về hàng dài các tổng về sau. Nhưng các tổng về sau đều nằm sát con số $s$, nơi chấm sáng của Oliver đứng yên. Trung bình của những số gần như đều sát $s$ thì cũng sát $s$.

Hãy nói cho chính xác, trước hết bằng con số. Chấm sáng ở mép cách đích $s$ nhiều nhất bằng bước nhảy kế tiếp. Vậy từ $s_{100}$ trở đi, mỗi tổng cách $s$ nhiều nhất $\frac1{100}$. Các tổng từ $s_0$ đến $s_{99}$ cách nhiều nhất $1$. Trọng số của chúng là

$$1-x^{100}=(1-x)(1+x+\cdots+x^{99})\le100\,(1-x).$$

Do đó độ cao của Alice sai nhiều nhất

$$100\,(1-x)+\tfrac1{100}.$$

Ở vạch $0{,}9999$, số này là $0{,}02$, và càng gần mép thì phần thứ nhất càng tiến về $0$.

Lý lẽ ấy dùng được cho mọi ngọn đèn có chấm sáng đứng yên ở vạch $1$, và cho mọi mức sai số cho phép. Chọn trước một mức. Từ một số $N$ nào đó trở đi, mọi tổng cách $s$ không quá một nửa mức ấy. $N$ tổng đứng trước chỉ là một đám đông hữu hạn, và trong đó có một tổng cách xa nhất, cứ gọi khoảng cách ấy là $D$. Đám đông này làm lệch trung bình nhiều nhất $N(1-x)D$. Alice chỉ cần đi đủ gần mép để ép số ấy xuống dưới nửa còn lại. Vậy độ cao của cô tiến về $s$. Đó là **định lý Abel**. Định lý cũng đúng với vòng sáng có bán kính $R$ bất kỳ: hãy lấy $R$ làm đơn vị đo các vạch, khi ấy nhãn số $n$ là $c_nR^n$. Định lý còn đúng ở vạch sơn bên trái: ở đó phần góp của các sợi số lẻ đổi dấu, mọi thứ khác vẫn như cũ.

![Hình 3. Các tổng của Oliver. Những tổng đầu nằm xa đích, nhưng chỉ có hữu hạn. Mọi tổng về sau nằm trong dải hẹp.](figs/03-vi.svg)

::: {.verse}
**Hai chiếc ghế**

| Cậu ngồi canh mép sáng kia,
| Chấm lên chấm xuống, đêm khuya vẫn ngồi.
| Cô đi, bấc cháy đủ rồi,
| Những con số cũ lần hồi nhẹ đi.
| Vạch sơn còn cách li ti,
| Độ cao hai phía khác gì nữa đâu.
:::

## Giờ đọc được gì trên vạch sơn

Đường đi của Alice dễ theo, vì trong vòng sáng ta đã biết các đường cong. Diện tích dưới $\frac1{1+x}$ từ $0$ đến $x$ thay đổi không có bước nhảy, và tiến về diện tích từ $0$ đến $1$. Vậy đó chính là con số ở chiếc ghế của Oliver. Bằng cách ấy, ba món nợ cũ được trả một lượt.

| Các nhãn của đèn | Trên vạch sơn | Giá trị |
|---|---|---|
| $0,1,-\frac12,\frac13,\ldots$ | $1-\frac12+\frac13-\frac14+\cdots$ | $\ln2=0{,}6931\ldots$ |
| $0,1,0,-\frac13,0,\frac15,\ldots$ | $1-\frac13+\frac15-\frac17+\cdots$ | $\frac\pi4=0{,}7853\ldots$ |
| $1,\frac12,-\frac18,\frac1{16},\ldots$ | $1+\frac12-\frac18+\frac1{16}-\cdots$ | $\sqrt2=1{,}4142\ldots$ |

Ở hàng thứ nhất, con số là diện tích dưới $\frac1{1+x}$ từ $0$ đến $1$. Ở hàng thứ hai, đó là diện tích dưới ngọn đồi thoai thoải $\frac1{1+x^2}$. Hai diện tích ấy đúng là $\ln2$ và $\frac\pi4$, điều này ta tạm tin cho đến chương sau. Hàng thứ ba dành cho cô thợ dệt thảm. Kể từ sợi số $1$, các phần góp đổi dấu luân phiên, và phần góp sau nhỏ hơn phần góp trước, vì thừa số $\frac{n-1/2}{n+1}$ nhỏ hơn $1$. Chúng cũng tiến về $0$ (điều này ta tạm tin), nên chấm sáng đứng yên, và rốt cuộc cô thợ vẫn được đứng ở vạch $1$.

Nhưng ngồi trên vạch sơn thì phải đợi lâu. Với $\frac\pi4$, một nghìn sợi bấc cháy mới cho $0{,}7851$, tức chỉ đúng ba chữ số.

![Hình 4. Ba ngọn đèn ở mép phải. Đường cong nào cũng chạy liền một mạch tới đúng điểm đọc được trên vạch sơn.](figs/04-vi.svg)

## Chấm sáng nhảy mãi

Rồi bác giữ đèn đổi các nhãn thành $1,-1,1,-1,\ldots$. Oliver đọc $1,0,1,0,1,0$, và các bước nhảy không hề nhỏ đi. Cậu đọc cho đến lúc ngáp dài. Chấm sáng này không bao giờ đứng yên.

Còn Alice vẫn đi tới mép êm ả như lần trước. Trong vòng sáng, đèn này cho $\frac1{1+x}$, và số ấy tiến về $\frac12$. Phép lấy trung bình giải thích được chuyện này. Các tổng $1$ và $0$ thay phiên nhau, mà gần mép thì hai tổng cạnh nhau nặng gần như nhau, nên trung bình rơi vào giữa.

Vậy định lý chỉ đi theo một chiều. Nếu chấm sáng ở mép đứng yên thì độ cao của Alice cũng tiến về đúng con số ấy. Còn nếu độ cao của Alice tiến về một con số, chấm sáng ở mép vẫn có thể nhảy mãi. Trước hết phải xét tổng ngay trên vạch sơn, sau đó mới được hỏi đường cong xem giá trị là bao nhiêu.

![Hình 5. Độ cao của Alice tiến về một phần hai. Trên vạch sơn, chấm sáng nhảy giữa 1 và 0 và không có giá trị nào.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Nếu các tổng đứng yên thì Alice cũng tới cùng con số. Đường ngược lại bị chặn, và có một ngọn đèn làm chứng.](figs/06-vi.svg)

Đêm đã muộn, Alice mang đèn của mình về treo cạnh ngọn đèn kia. Có một lúc cả hai cùng cháy trên vạch $0$, và trên tường có hai chấm sáng, chấm này ở trên chấm kia. Bác giữ đèn nhìn hết chấm này sang chấm khác. "Người ta vẫn nhờ bác cộng hai độ cao, và việc ấy bác làm được, từng sợi bấc một," bác nói. "Nhưng hôm nay có người lại xin tích."

## Bí mật toán học

> **Định lý Abel.** Cho $\sum_{n\ge0}c_n$ hội tụ và có tổng $s$. Khi đó $f(x)=\sum_{n\ge0}c_nx^n$ hội tụ với $|x|<1$. Nếu $x$ tiến về $1$ từ phía dưới, tức từ trong vòng sáng, thì $f(x)$ tiến về $s$:
>
> $$\lim_{x\to1^-}f(x)=s.$$
>
> Chứng minh dựa vào $f(x)-s=(1-x)\sum_{n\ge0}(s_n-s)\,x^n$, với các **tổng riêng** $s_n=c_0+\cdots+c_n$, tức các tổng Oliver đọc được. Mệnh đề đảo thì sai.

Dấu trừ nhỏ trong $x\to1^-$ nghĩa là "từ phía dưới". Bây giờ cho bán kính là $R$. Nếu chuỗi hội tụ tại $R$, hãy dùng định lý với các nhãn $c_nR^n$ và vạch $\frac xR$. Nếu chuỗi hội tụ tại $-R$, hãy dùng với $c_n(-R)^n$ và $-\frac xR$. Trong cả hai trường hợp, các phần góp vẫn là $c_nx^n$ như trước. Vậy tổng của một chuỗi lũy thừa liên tục trên mọi vạch mà chuỗi hội tụ, kể cả hai đầu. Mệnh đề đảo sẽ là: nếu $f(x)$ có giới hạn khi $x\to1^-$ thì $\sum c_n$ hội tụ. Các nhãn $1,-1,1,-1,\ldots$ bác bỏ điều đó.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai đường tới mép | Một người ngồi thắp từng sợi, một người đi với mọi sợi | Thấy rõ điều cần chứng minh |
| Nhãn là hiệu hai tổng | Mỗi tổng có mặt trong hai phần góp | Biến một tổng thành một trung bình |
| Trọng số $(1-x)x^n$ | Gần mép, các tổng đầu nhạt dần | Biết rằng chỉ các tổng về sau đáng kể |
| Định lý Abel | Alice đi tới đúng nơi chấm sáng đứng yên | Tính $\ln2$, $\frac\pi4$, $\sqrt2$ |
| Không có đường về | $1,0,1,0$ và chuyến đi êm ả tới $\frac12$ | Xét tổng trước, dùng đường cong sau |

## Thử nghĩ xem

1. Chuỗi $1-\frac14+\frac17-\frac1{10}+\cdots$ hội tụ. Tổng của chuỗi là diện tích từ $0$ đến $1$ dưới đường cong nào?
2. Alice đứng ở vạch $0{,}99$. $50$ tổng đầu cộng lại có trọng số bao nhiêu? Hãy tìm một vạch mà ở đó trọng số ấy dưới $1$ %.
3. Với các nhãn $1,-2,3,-4,\ldots$, đi tới vạch $1$ thì gặp số nào? Còn trên vạch sơn thì đọc được gì?

::: {.answers}
**Lời giải.** 1. Đèn này có các phần góp $x,-\frac{x^4}4,\frac{x^7}7,\ldots$, và đèn độ dốc $1-x^3+x^6-\cdots$ của nó cho $\frac1{1+x^3}$. Theo định lý Abel, tổng ấy là diện tích dưới $\frac1{1+x^3}$ từ $0$ đến $1$. 2. $1-0{,}99^{50}$, khoảng $39{,}5$ %. Trọng số nhiều nhất là $50(1-x)$, nên vạch $0{,}9999$ đã đủ gần, nhiều nhất $0{,}5$ %. 3. Đèn này cho $\frac1{(1+x)^2}$, nên độ cao của Alice tiến về $\frac14$. Trên vạch sơn thì không đọc được gì: ngay các phần góp cũng không tiến về $0$.
:::

## Ghi chú lịch sử

**Một lá thư từ Berlin.** Trong chuyến đi châu Âu, Niels Henrik Abel ở lại Berlin và kết bạn với August Leopold Crelle, người sắp mở một tạp chí toán học. Từ đó Abel viết cho thầy cũ Holmboe rằng ông vừa sáng mắt ra, bất ngờ hết sức. Ngoài những trường hợp thật đơn giản, trong cả toán học không có lấy một chuỗi vô hạn nào có tổng được xác định chặt chẽ. Vậy mà phần lớn vẫn đúng, ông viết thêm, và ông đang tìm xem vì sao. Định lý giới hạn của ông có từ năm 1826.

*Nguồn: "Niels Henrik Abel" và "Alfred Tauber", MacTutor, Đại học St Andrews.*

**Đường về, kèm một điều kiện.** Năm 1897, Alfred Tauber công bố một định lý về chuỗi vô hạn. Ông chỉ ra rằng có thể đảo định lý Abel nếu thêm một điều kiện cho các nhãn. Ông sống chủ yếu nhờ một công ty bảo hiểm ở Vienna, nơi ông đứng đầu bộ phận toán học, và mãi đến năm 1908 trường đại học mới cho ông một chân trợ giảng. Hardy và Littlewood đặt tên Tauber cho loại định lý này. Ngày 28 tháng 6 năm 1942, Đức Quốc xã đưa ông vào trại Theresienstadt, và ông bị sát hại ở đó ngày 26 tháng 7.

*Nguồn: "Alfred Tauber", MacTutor, Đại học St Andrews.*
