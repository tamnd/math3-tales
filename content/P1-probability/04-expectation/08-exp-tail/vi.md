---
title: Đếm những lá thư còn lại
form: 2
quote: "Một lá thư nằm trong túi năm buổi sáng là năm lá thư, đối với người phải vác nó."
by: "Bác đưa thư, nói với ông Edmund"
---

Túi của bác đưa thư rất to, và phần lớn thư trong đó hôm qua đã nằm ở đấy rồi. Có thư gửi cho người đang đi xa, có thư ghi địa chỉ không ai đọc nổi, lại có một lá gửi cho "quý bà đội mũ". Cứ mỗi lá thư, mỗi sáng còn nằm trong túi, bưu điện trả người vác 1 xu. Ông Edmund muốn biết như thế trung bình một lá thư tốn bao nhiêu.

Ông đã ghi lại 100 lá thư và số buổi sáng mỗi lá được vác đi:

| Số buổi sáng trong túi | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Số lá thư | 30 | 30 | 20 | 10 | 10 |
| Số buổi nhân số thư | 30 | 60 | 60 | 40 | 50 |

Hàng cuối cộng lại được 240 xu, nên trung bình là $2{,}4$ buổi sáng. Tính vậy là đúng, vẫn là thanh đồng ở truyện 4.1, lần này có năm cái móc. Ông mất một giờ vì đã tính từng lá thư một, và mỗi lá hai lần.

Bác đưa thư chỉ mất ba phút. Bác kể: buổi sáng đầu tiên, cả 100 lá thư nằm trong túi. Buổi thứ hai đã đi mất 30 lá, bác vác 70. Rồi 40, rồi 20, rồi 10, rồi túi rỗng. Bác cộng lại: $100+70+40+20+10=240$.

"Trùng hợp đấy," ông Edmund nói.

## Vẫn là những chiếc hộp ấy

Không phải trùng hợp. Để Alice vẽ cho mà xem. Với mỗi lá thư, cô đặt một chiếc hộp nhỏ cho mỗi buổi sáng nó được vác đi, xếp thành một hàng bắt đầu từ bên trái. Lá thư được vác 3 buổi thì có 3 hộp. Hàng dài cô xếp ở dưới, hàng ngắn xếp ở trên, thế là hiện ra một cầu thang. Một trăm hàng thì tốn giấy quá, nên trong Hình 1, mỗi hàng thay cho mười lá thư được vác số buổi như nhau.

![Hình 1. Những chiếc hộp của một trăm lá thư. Mỗi hộp trong hình là mười lá thư trong một buổi sáng, tức là 10 xu. Bên trái đếm hộp theo hàng, bên phải đếm theo cột.](figs/01-vi.svg)

Ông Edmund đếm theo **hàng**: mỗi lá thư nằm trong túi bao lâu? Bác đưa thư đếm theo **cột**: sáng nay có bao nhiêu lá thư? Ở cột đầu có mọi lá thư, ở cột thứ hai có những lá được vác ít nhất 2 buổi, và cứ thế. Mỗi xu là một chiếc hộp, và cả hai cùng đếm những chiếc hộp ấy. Đây lại là chiếc khăn giấy xoay ngang ở truyện 4.4.

Bây giờ chia cho 100, và số lá thư trở thành xác suất. Gọi $N$ là số buổi sáng của một lá thư. Trong cột $n$ là những lá có $N\ge n$. Vậy ta có

$$\mathbb{E}[N]=\mathbb{P}(N\ge1)+\mathbb{P}(N\ge2)+\mathbb{P}(N\ge3)+\cdots$$

Với các lá thư, đó là $1+0{,}7+0{,}4+0{,}2+0{,}1=2{,}4$. Trung bình của một thời gian chờ là tổng các xác suất để **vẫn còn đang chờ**.

Không phải nhân gì nữa cả. Nếu không có cột cuối cùng, vì một lá thư có thể nằm lại bao nhiêu buổi cũng được, quy tắc vẫn đúng. Hộp nào cũng được cộng thêm, mà truyện 4.1 đã cho thấy chỉ khi có cả lãi lẫn lỗ thì đổi thứ tự mới sinh chuyện. Nếu tổng các cột vượt qua mọi số thì tổng các hàng cũng thế, và trung bình là vô cực theo cả hai cách.

## Đừng đếm buổi tối hôm trước

Oliver muốn cho thật cẩn thận. Cậu cộng cả ngày số 0, vì lá thư nào chẳng nằm trong túi ít nhất 0 buổi sáng. Cậu được

$$1+1+0{,}7+0{,}4+0{,}2+0{,}1=3{,}4$$

Kết quả thừa ra đúng 1. Lá thư được vác 3 buổi có hộp số 1, số 2, số 3, còn hộp số 0 thì không có. **Tổng bắt đầu từ $n=1$.** Nếu quên, bạn hãy lấy một lá thư chỉ nằm trong túi đúng một buổi. Trung bình phải là 1, và riêng $\mathbb{P}(N\ge1)=1$ đã đủ.

::: {.verse}
**Thư còn trong túi**

| Hôm đầu vác đủ một trăm,
| Hôm sau bảy chục còn nằm trên vai.
| Bốn mươi lá hẹn ngày mai,
| Hai mươi, một chục, đợi hoài ai đây?
|
| Người ngồi hỏi lá thư này
| Nằm trong chiếc túi mấy ngày mới xong.
| Người đi chỉ đếm trong lòng
| Sáng nay còn mấy, gộp chung cũng bằng.
:::

## Ông khách tung đồng xu

Bạn còn nhớ ông khách ở truyện 4.1, sáng nào ăn sáng cũng tung đồng xu cho đến khi ra mặt ngửa đầu tiên. Thanh đồng của ông xuyên qua cả bức tường phòng kế toán, và ta phải dùng một mẹo nhỏ với phần còn thiếu mới tìm được trung bình 2. Bây giờ thì sao?

Khi nào ông còn phải tung lần thứ $n$? Khi cả $n-1$ lần đầu đều ra mặt sấp, và xác suất của việc ấy là $\frac12$ nhân với chính nó đủ $n-1$ lần. Vậy các cột là

$$1+\tfrac12+\tfrac14+\tfrac18+\cdots=2$$

Sau cột đầu tiên còn thiếu 1 mới đủ 2, và mỗi cột mới bù được một nửa phần còn thiếu. Vì thế tổng tới gần 2 bao nhiêu cũng được, và nó bằng 2.

Nếu dùng xúc xắc, ông sẽ gieo cho đến khi ra mặt sáu đầu tiên. Khi ấy, sau mỗi lần gieo, xác suất còn phải gieo tiếp chỉ bằng $\frac56$ lần trước, nên các cột là $1$, $\frac56$, $\frac{25}{36}$ và cứ thế. Ta so tổng ấy với 6. Sau cột đầu tiên còn thiếu 5. Cột thứ hai thêm $\frac56$, bằng một phần sáu của 5. Bây giờ còn thiếu $\frac{25}6$, và cột thứ ba thêm $\frac{25}{36}$, lại đúng một phần sáu. Vậy mỗi lần, phần còn thiếu chỉ bằng $\frac56$ lần trước. Nó nhỏ dần về 0, và trung bình là 6 lần gieo. Cũng như thế, nếu mỗi lần thử thành công với xác suất $q$ thì mỗi cột bù được đúng $q$ phần của số còn thiếu để tới $\frac1q$, và số lần thử trung bình là $\frac1q$. Một việc có xác suất một phần năm mươi bắt ta đợi trung bình 50 lần.

![Hình 2. Xác suất còn phải tung hoặc gieo tiếp, với đồng xu và với xúc xắc. Các cột của đồng xu có tổng diện tích 2, còn của xúc xắc, kéo dài mãi, có tổng diện tích 6.](figs/02-vi.svg)

## Lại một thanh cân không kẽ hở

Chuyến phà thì không có cột nào, vì độ trễ có thể là một số bất kỳ từ 0 đến 60 phút. Nhưng ta có thể đứng trên bến mà nhìn đồng hồ. Ở mỗi thời điểm $x$ đều có một xác suất để phà vẫn chưa tới. Tấm ván của truyện 4.2 là một tam giác dài 60, có diện tích 1. Bên phải thời điểm $x$ là một tam giác nhỏ hơn, cùng hình dáng, dài $60-x$. Tại $x=30$, nó dài bằng một nửa và cao bằng một nửa, nên diện tích là $\frac14$. Với $x$ bất kỳ, cả chiều dài lẫn chiều cao đều được nhân với $\frac{60-x}{60}=1-\frac x{60}$, nên xác suất cần tìm là

$$\mathbb{P}(X>x)=\Bigl(1-\frac x{60}\Bigr)^2$$

Nó bắt đầu từ 1 và giảm về 0 ở phút 60. Bây giờ hãy làm cho các cột hẹp đến đâu tùy ý. Cầu thang biến thành một đường cong, và tổng biến thành diện tích dưới đường cong ấy. Diện tích đó là trung bình. Có hai điều ta tạm tin mà chưa chứng minh: làm như vậy không mất mát gì, và phần nằm dưới một đường cong dạng này bằng một phần ba hình chữ nhật bao quanh nó. N1, tập về giải tích, chứng minh cả hai.

$$\int_0^{60}\Bigl(1-\frac x{60}\Bigr)^2dx=\frac{60}3=20$$

Lại đúng 20 phút. Quy tắc này chỉ cần xác suất để ta vẫn còn đang chờ. Ở đây ta lấy xác suất ấy từ tấm ván, nhưng ra bến đứng nhiều ngày rồi đếm cũng được.

![Hình 3. Xác suất để phà vẫn chưa tới sau x phút. Diện tích dưới đường cong là trung bình, 20 phút, bằng diện tích hình chữ nhật xám.](figs/03-vi.svg)

## Một trò chơi không ai định giá nổi

Tối cuối cùng, một người lạ bước vào văn phòng. Ông ta không định mua bảo hiểm. Ông ta có một trò chơi, và hỏi giá công bằng của nó. Người ta tung đồng xu cho đến khi ra mặt ngửa đầu tiên. Nếu ra ngay lần thứ nhất, người chơi được 2 xu, lần thứ hai được 4, lần thứ ba được 8, và cứ thêm một lần tung thì số tiền gấp đôi.

Ông Edmund lấy một tờ giấy mới.

| Mặt ngửa đầu tiên ở lần | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Người chơi được | 2 | 4 | 8 | 16 | 32 |
| Xác suất | $\frac12$ | $\frac14$ | $\frac18$ | $\frac1{16}$ | $\frac1{32}$ |
| Số tiền nhân xác suất | 1 | 1 | 1 | 1 | 1 |

Cái móc nào cũng góp thêm 1 xu, mà không có cái móc cuối cùng. Trung bình là vô cực, như những cơn nấc ở truyện 4.1. Người chơi trả bao nhiêu thì theo bảng này trò chơi vẫn đáng giá hơn, nên không có giá nào là công bằng. Nhưng bạn có chịu trả 100 xu để chơi không? Có trả 20 xu không? Trong 16 trường hợp thì 15 trường hợp bạn nhận lại không quá 16 xu.

![Hình 4. Trong trò chơi gấp đôi, cái móc nào cũng kéo với một sức như nhau, 1 xu, và móc thì nhiều vô tận.](figs/04-vi.svg)

Ông Edmund hỏi về cái hòm của người lạ. "Trong đó có bao nhiêu?" Người lạ mở ra, có 1024 xu. Vậy ông ta đủ tiền trả cho mười lần tung, vì $2^{10}=1024$, và không ai được nhiều hơn, dù đồng xu cứ ra mặt sấp bao lâu đi nữa. Mười cái móc đầu mỗi cái cho 1 xu. Còn lại một trường hợp: cả mười lần đều ra mặt sấp. Xác suất của nó là $\frac1{1024}$, và khi ấy người lạ trả hết số tiền mình có, 1024 xu. Phần này góp $1024\cdot\frac1{1024}=1$ xu nữa. **Giá công bằng là 11 xu.** Nếu cái hòm lớn gấp khoảng một nghìn lần, chứa $2^{20}$ xu, thì giá cũng chỉ là 21.

![Hình 5. Những cái hòm chứa 32, 1024 và 1 048 576 xu, không vẽ theo tỉ lệ. Mỗi lần cái hòm lớn gấp đôi, giá chỉ thêm 1 xu.](figs/05-vi.svg)

Cái bảng lúc nãy ghi cả những số tiền mà không cái hòm nào trả nổi, và chỉ vì thế mà trung bình của nó là vô cực.

## Con đường đã đi

![Hình 6. Từ cái túi của bác đưa thư tới một cái hòm có đáy.](figs/06-vi.svg)

Người lạ không chịu bán trò chơi của mình với giá 11 xu. Ông Edmund xếp giấy tờ vào cặp. Chuyến phà của ông phải cập bến lúc chín giờ, tức là trung bình thì chín giờ hai mươi nó sẽ tới.

Ông để lại thanh đồng cho Alice và Oliver. Các vạch trên đó đã bị móc cọ mòn hết, không có bảng nào kèm theo, và một đầu nặng hơn đầu kia. Oliver nhắm mắt, đặt nó lên hai ngón tay, chỗ nào cũng được. Không nhìn và không tính, các ngón tay của bạn có tìm ra điểm giữ thăng bằng của một thanh như thế không?

## Bí mật toán học

> Với một biến ngẫu nhiên không bao giờ âm, có thể tìm kỳ vọng (trung bình) từ các xác suất "vẫn còn đang chờ".
>
> **Số nguyên:** nếu $N$ chỉ nhận các giá trị $0,1,2,\ldots$ thì
>
> $$\mathbb{E}[N]=\sum_{n=1}^\infty\mathbb{P}(N\ge n)$$
>
> **Tấm ván:** nếu $X\ge0$ có hàm mật độ thì
>
> $$\mathbb{E}[X]=\int_0^\infty\mathbb{P}(X>x)\,dx$$
>
> **Đợi lần thành công đầu tiên:** nếu mỗi lần thử thành công với xác suất $q>0$, bất kể các lần khác ra sao, thì số lần thử trung bình là $\dfrac1q$.

Dòng đầu bảo ta: hãy cộng các xác suất để $N$ ít nhất là 1, ít nhất là 2, và cứ thế. Hai vế có thể là vô cực, và khi ấy cả hai cùng là vô cực. Dòng thứ hai là diện tích dưới đường cong "vẫn còn đang chờ". Cả hai quy tắc đều không nhận giá trị âm.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàng và cột | Những chiếc hộp của các lá thư | Đếm cùng một thứ theo cách khác |
| Vẫn còn đang chờ | Cái túi ở buổi sáng thứ $n$ | Tìm trung bình mà không phải nhân |
| Bắt đầu từ 1 | Không có hộp cho tối hôm trước | Khỏi thừa ra 1 |
| $\frac1q$ lần | Ông khách tung đồng xu lúc ăn sáng | Đợi lần thành công đầu tiên |
| Diện tích dưới đường cong | Bến phà và đồng hồ | Cùng quy tắc ấy khi không có kẽ hở |
| Trung bình vô cực | Cái hòm không đáy | Xem lại bảng trước khi xem giá |

## Thử nghĩ xem

1. Hãy tìm trung bình của con xúc xắc từ các xác suất để ra ít nhất 1, ít nhất 2, cho tới ít nhất 6.
2. Gieo hai con xúc xắc, gọi $M$ là số lớn hơn trong hai số. Xác suất để cả hai số đều nhỏ hơn $n$ là $\frac{(n-1)^2}{36}$. Trung bình của $M$ là bao nhiêu?
3. Trong trò chơi gấp đôi, cái hòm chứa $2^m$ xu. Giá công bằng là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Các xác suất là $\frac66;\ \frac56;\ \frac46;\ \frac36;\ \frac26;\ \frac16$. Cộng lại được $\frac{21}6=3{,}5$. 2. $\mathbb{P}(M\ge n)=1-\frac{(n-1)^2}{36}$. Cộng với $n$ từ 1 đến 6, ta được $6-\frac{0+1+4+9+16+25}{36}=\frac{161}{36}\approx4{,}47$. 3. $m$ lần tung đầu, mỗi lần góp 1 xu. Phần còn lại có xác suất $\frac1{2^m}$ và được $2^m$ xu, tức là thêm 1 nữa. Giá là $m+1$ xu.
:::

## Ghi chú lịch sử

**Trò chơi St Petersburg.** Nicolaus Bernoulli đưa trò chơi gấp đôi vào một lá thư gửi Montmort năm 1713. Ngày nay nó có tên là nghịch lý St Petersburg, theo nơi Daniel Bernoulli công bố câu trả lời nổi tiếng nhất, năm 1738: tập công trình của viện hàn lâm ở St Petersburg. Daniel không nhìn vào cái hòm mà nhìn vào người chơi. Ông giả định rằng thêm một đồng tiền thì đáng giá nhiều với người nghèo và đáng giá ít với người giàu, nên giá trị của tiền đi theo một đường cong càng lên cao càng thoải. Với đường cong ấy, một ngọn đồi, giá trị trung bình của trò chơi là hữu hạn. Ông còn dùng ý tưởng này cho bảo hiểm.

*Nguồn: MacTutor, Đại học St Andrews: Daniel Bernoulli; Earliest Known Uses of Some of the Words of Mathematics, các mục "St. Petersburg paradox" và "Moral expectation".*
