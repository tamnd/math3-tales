---
title: Lời hứa từ hai con số
form: 2
quote: "Xin gửi cho chúng tôi cái bảng. Nếu không còn bảng, xin gửi cho chúng tôi người đã vứt nó đi."
by: "Hãng lớn ở thủ đô, thư gửi ông Edmund"
---

Hãng bảo hiểm cũng có lúc gặp vận rủi, nên chính nó cũng mua bảo hiểm, ở một hãng lớn hơn tại thủ đô. Một hôm, từ đó có thư gửi về, đến muộn hai tuần, và ông Edmund đã kịp phàn nàn về bưu điện trước khi đọc. Hãng lớn viết rằng mọi thiệt hại từ 100 xu trở lên họ sẽ trả thay. Để làm việc đó, họ muốn biết một điều về từng hợp đồng: *Xác suất để thiệt hại của một tháng là 100 xu trở lên bằng bao nhiêu?*

Hợp đồng nằm trên cùng là hợp đồng về những chậu hoa hay rơi từ ban công phố Vườn. Trên đó ghi hai con số: trung bình 20, độ lệch chuẩn 10. Cái bảng thì trước đây ở trong tủ. Người thư ký đã dọn tủ gọn gàng đến thế đang nhìn xuống sàn nhà.

"Vậy mình viết là không biết," Oliver nói.

"Có hai con số đâu phải là không có gì," Alice nói. "Xác suất ấy có thể là một nửa không? Có thể là chín phần mười không? Biết được điều gì không thể xảy ra thì cũng là một câu trả lời."

![Hình 1. Tất cả những gì còn lại của cái bảng: hai con số và một ngăn tủ trống.](figs/01-vi.svg)

## Một trăm mảnh giấy và 2000 xu

Trước hết hãy chỉ dùng trung bình, 20 xu. Ta còn biết thêm rằng thiệt hại không bao giờ âm, vì chưa có chậu hoa nào rơi xuống mà chữa lành được một cái đầu.

Hãy hình dung toàn bộ xác suất là 100 mảnh giấy, mỗi mảnh ứng với một phần trăm. Trên mỗi mảnh ghi một mức thiệt hại. Ta không biết đó là những số nào, nhưng trung bình là 20, nghĩa là một trăm mức thiệt hại cộng lại được 2000 xu. Chẳng hạn mảnh nào cũng ghi 20, hoặc 20 mảnh ghi 100 còn 80 mảnh kia ghi 0.

Bao nhiêu mảnh có thể ghi 100 xu trở lên? Nếu có 21 mảnh thì riêng chúng đã cần 2100 xu, trong khi cả thảy chỉ có 2000. Các mảnh khác không bù lại được, vì không mảnh nào ghi số âm. Vậy có nhiều nhất 20 mảnh như thế, và xác suất **nhiều nhất là $\frac{20}{100}=\frac15$**.

Đó là một lời hứa về cái bảng mà không ai được xem. Và khi chỉ biết trung bình, ta không thể hứa một con số nhỏ hơn, vì 20 mảnh ghi 100 cùng 80 mảnh ghi 0 đạt đúng tới $\frac15$.

Còn với thiệt hại $a$ xu và một trung bình bất kỳ? Mảnh giấy thì hợp với phần trăm, nhưng bảng có thể có những trọng lượng khác, hoặc là một tấm ván không kẽ hở. Cách nghĩ vẫn như cũ. Trường hợp nào cho ít nhất $a$, ta chỉ ghi $a$. Mọi trường hợp khác ta ghi 0. Không giá trị nào lớn lên, nên trung bình cũng không lớn lên. Mà trung bình của bảng mới thì dễ tính: đó là $a$ nhân với xác suất cần tìm. Vì thế

$$a\cdot\mathbb{P}(X\ge a)\le\mathbb{E}[X],\qquad\text{suy ra}\qquad\mathbb{P}(X\ge a)\le\frac{\mathbb{E}[X]}a$$

Đây là **bất đẳng thức Markov**. Số ở vế phải gọi là một **cận trên**: xác suất có thể nhỏ hơn, nhưng không thể lớn hơn. Với $a=100$, nó lại cho $\frac{20}{100}$.

![Hình 2. Một ví dụ có trung bình 20. Mảnh nào từ 100 trở lên bị cắt còn 100, mảnh nào nhỏ hơn bị cắt còn 0. Phần còn lại không thể nhiều hơn lúc đầu.](figs/02-vi.svg)

Đừng quên điều kiện! Giả sử một hợp đồng hoặc lỗ 140 xu, hoặc lãi 100 xu, mỗi trường hợp có xác suất $\frac12$. Trung bình là $\frac12\cdot140-\frac12\cdot100=20$. Thế mà xác suất lỗ từ 100 xu trở lên là một nửa, lớn hơn một phần năm nhiều. Khi trên thanh có cả lãi, một quả cân bên trái có thể gánh cho các quả cân bên phải, và lời hứa mất hiệu lực.

## Con số thứ hai góp sức

Ông Edmund thấy một phần năm là quá nhiều. "Người ta sẽ cười ta mất," ông nói. Nhưng ta chưa hề dùng tới độ lệch chuẩn, và ở đây có một mẹo.

Độ lệch chuẩn là 10, nên phương sai là 100. Phương sai lại cũng là một trung bình, trung bình của $(X-20)^2$. Mà bình phương thì không bao giờ âm! Như vậy lời hứa của Markov dùng được cho bình phương khoảng cách.

Hãy hỏi: thiệt hại có cách 20 ít nhất 30 xu không, về phía nào cũng được? Hỏi thế cũng là hỏi bình phương khoảng cách có ít nhất bằng $30^2=900$ không. Trung bình của bình phương ấy là 100. Do đó

$$\mathbb{P}(\lvert X-20\rvert\ge30)=\mathbb{P}\bigl((X-20)^2\ge900\bigr)\le\frac{100}{900}=\frac19$$

Với trung bình $\mu$ nào và khoảng cách $d>0$ nào cũng làm như thế: lấy phương sai chia cho bình phương khoảng cách.

$$\mathbb{P}(\lvert X-\mu\rvert\ge d)\le\frac{\operatorname{Var}(X)}{d^2}$$

Đây là **bất đẳng thức Chebyshev**. Người ta hay nói nó theo độ lệch chuẩn. Ba mươi xu là 3 lần độ lệch chuẩn, còn $\frac19$ là $\frac1{3^2}$. Nếu $d$ bằng $k$ lần độ lệch chuẩn thì bình phương khoảng cách là $d^2=k^2\sigma^2$, còn phương sai là $\sigma^2$. Chia cho nhau thì $\sigma^2$ biến mất: phần trọng lượng nằm cách trung bình từ $k$ lần độ lệch chuẩn trở lên nhiều nhất là $\frac1{k^2}$.

| Khoảng cách tới trung bình | Xác suất ở ngoài không quá | Xác suất ở trong ít nhất |
|---|---:|---:|
| 1 lần độ lệch chuẩn | 1 | 0 |
| 2 lần độ lệch chuẩn | $\frac14$ | $\frac34$ |
| 3 lần độ lệch chuẩn | $\frac19$ | $\frac89$ |
| 5 lần độ lệch chuẩn | $\frac1{25}$ | $\frac{24}{25}$ |
| 10 lần độ lệch chuẩn | $\frac1{100}$ | $\frac{99}{100}$ |

Hàng đầu tiên không nói lên điều gì, vì xác suất nào chẳng nhiều nhất là 1. Từ 2 lần độ lệch chuẩn trở đi mới có cái để bám vào.

![Hình 3. Lời hứa theo từng bước dài một độ lệch chuẩn. Ít nhất ba phần tư trọng lượng nằm trong hai bước, ít nhất tám phần chín nằm trong ba bước.](figs/03-vi.svg)

Giờ thì đến lá thư. Từ 20 đến 100 là 80 xu, tức 8 lần độ lệch chuẩn. Vậy xác suất nhiều nhất là $\frac1{8^2}=\frac1{64}$. Con số này tính gộp cả hai phía, nên chỉ tính một phía thì nó càng đúng.

::: {.verse}
**Gửi hãng lớn**

| Bảng kia tìm mãi chẳng ra,
| Còn hai con số, thế mà đủ tin.
| Bảng nào ta chẳng được nhìn,
| Điều ta đã hứa, ta xin giữ lời.
|
| Ra ba lần độ lệch thôi,
| Tám phần trong chín phải ngồi ở trong.
| Tuy còn rộng quá, yên lòng:
| Bảng nào rồi cũng nằm trong lời này.
:::

## Lời hứa có quá dè dặt không?

Oliver không thích con số $\frac14$, cũng không thích hai chữ "nhiều nhất". "Có khi lúc nào nó cũng ít hơn hẳn," cậu nói. Thế là họ đi tìm một cái bảng chạm đúng mức đã hứa. Bảng ấy phải đặt càng nhiều trọng lượng càng tốt ở đúng vạch, phần còn lại để ở giữa, nơi không tốn gì:

$$0\ \text{với}\ \tfrac18;\qquad20\ \text{với}\ \tfrac34;\qquad40\ \text{với}\ \tfrac18$$

Trung bình là 20. Phương sai là $\frac14\cdot20^2=100$, nên độ lệch chuẩn là 10. Xác suất nằm cách xa ít nhất 2 lần độ lệch chuẩn là $\frac18+\frac18=\frac14$. Không ai có thể thay $\frac14$ bằng một số nhỏ hơn cho tất cả các bảng cùng lúc, vì với bảng này thì sẽ sai.

![Hình 4. Một bảng chạm đúng mức đã hứa cho 2 lần độ lệch chuẩn: một phần tư trọng lượng nằm đúng ở hai vạch.](figs/04-vi.svg)

Với riêng một bảng mà ta biết rõ, lời hứa thường quá rộng rãi. Ta vẫn còn bảng của chuyến phà, trễ tới một giờ và có trung bình 20. Trung bình của bình phương là 600, nên phương sai là $600-400=200$ và độ lệch chuẩn khoảng $14{,}1$. Xác suất trễ 50 phút trở lên là bao nhiêu?

| Điều biết về chuyến phà | Câu trả lời |
|---|---:|
| chỉ trung bình (Markov) | nhiều nhất $\frac{20}{50}=0{,}4$ |
| trung bình và độ lệch chuẩn (Chebyshev) | nhiều nhất $\frac{200}{30^2}\approx0{,}22$ |
| cả tấm ván | $\frac1{36}\approx0{,}03$ |

Vì thế, có bảng thì cứ tính bằng bảng. Lời hứa dành cho những ngày bảng đã mất.

![Hình 5. Cùng một câu hỏi về chuyến phà, với ba mức hiểu biết.](figs/05-vi.svg)

## Để bao nhiêu tiền trong ngăn kéo?

Lời hứa còn giúp ông Edmund theo chiều ngược lại. Ông muốn để trong ngăn kéo một số tiền sao cho xác suất những chậu hoa của một tháng vét sạch nó nhiều nhất là $\frac1{100}$.

Nếu chỉ có trung bình, ông phải viết $\frac{20}a=\frac1{100}$ và để vào ngăn kéo 2000 xu. Nếu có cả độ lệch chuẩn, ông đi sang phải 10 lần độ lệch chuẩn, vì $\frac1{10^2}=\frac1{100}$, và tới $20+10\cdot10=120$ xu. Nhờ con số thứ hai trên hợp đồng, ông bớt được 1880 xu trong ngăn kéo.

Khi nào thì chỉ cần để đúng trung bình, 20 xu, không hơn một xu nào? Chỉ khi độ lệch chuẩn bằng 0. Đưa phương sai 0 vào quy tắc, ta được $\frac0{d^2}=0$ với mọi khoảng cách $d$. Vậy xác suất nằm cách trung bình từ 1 xu trở lên là 0, từ một phần mười xu trở lên cũng là 0, từ một phần trăm xu trở lên cũng thế. Tất cả những trường hợp ấy gộp lại vẫn có xác suất 0. Giá trị bằng trung bình với xác suất 1, hay như người ta nói, **hầu chắc chắn** bằng trung bình.

## Con đường đã đi

![Hình 6. Từ một cái bảng đã mất tới một lời hứa.](figs/06-vi.svg)

"Nhiều nhất là một phần sáu mươi tư," ông Edmund viết cho hãng lớn, và ghi thêm ở dưới: *Điều này đúng cho mọi bảng có hai con số ấy, nên cũng đúng cho bảng của chúng tôi, dù nó đang ở đâu.* Uống trà xong, người ta tìm thấy cái bảng ấy dưới ấm trà. Trong một nửa số tháng, chậu hoa làm thiệt hại 10 xu, trong nửa còn lại là 30 xu. Thiệt hại 100 xu không thể xảy ra.

"Thế là mình đã nói đúng," Alice nói, "chỉ là nói hơi lịch sự." Ở bàn bên, hai thư ký đang cãi nhau về hóa đơn mua những tấm kính cửa sổ hình vuông. Một người lấy trung bình trước rồi mới bình phương. Người kia bình phương trước rồi mới lấy trung bình. Thứ tự có quan trọng không, và nếu có thì ai được số lớn hơn?

## Bí mật toán học

> Trung bình ở đây là kỳ vọng $\mathbb{E}[X]$, cũng viết là $\mu$.
>
> **Bất đẳng thức Markov:** nếu $X\ge0$ và $a>0$ thì
>
> $$\mathbb{P}(X\ge a)\le\frac{\mathbb{E}[X]}a$$
>
> **Bất đẳng thức Chebyshev:** nếu $X$ có trung bình $\mu$ và phương sai hữu hạn thì với mọi khoảng cách $d>0$
>
> $$\mathbb{P}(\lvert X-\mu\rvert\ge d)\le\frac{\operatorname{Var}(X)}{d^2}$$
>
> Nếu độ lệch chuẩn $\sigma$ khác 0 thì $d=k\sigma$ cho $\mathbb{P}(\lvert X-\mu\rvert\ge k\sigma)\le\dfrac1{k^2}$ với mọi $k>0$.
>
> **Độ lệch chuẩn bằng 0:** $\operatorname{Var}(X)=0$ khi và chỉ khi $\mathbb{P}(X=\mu)=1$.

Lời hứa thứ nhất chỉ cần trung bình, nhưng đòi hỏi các giá trị không bao giờ âm. Lời hứa thứ hai nhận mọi giá trị, nhưng cần một phương sai hữu hạn. Markov không cho biết gì nếu $a$ không lớn hơn trung bình, còn Chebyshev không cho biết gì khi $k$ chưa vượt quá 1.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Markov | 2000 xu chia cho 100 mảnh giấy | Hứa khi chỉ có trung bình |
| Không có giá trị âm | Khoản lãi gánh cho khoản lỗ | Kiểm tra trước khi hứa |
| Chebyshev | Markov dùng cho bình phương khoảng cách | Hứa khi có trung bình và độ lệch chuẩn |
| Ba quả cân | 0, 20 và 40 | Thấy rằng $\frac14$ không giảm được nữa |
| "Nhiều nhất" khác với "khoảng" | Cái bảng dưới ấm trà | Đọc đúng một lời hứa |

## Thử nghĩ xem

1. Một lá thư đi trung bình 10 ngày, và thời gian ấy không bao giờ âm. Bạn hứa được gì về trường hợp 30 ngày trở lên? Hứa thêm được gì nếu độ lệch chuẩn là 10 ngày?
2. Trung bình là 100 và độ lệch chuẩn là 20. Hứa được gì về các giá trị nằm hẳn giữa 60 và 140?
3. Vì sao bất đẳng thức Markov không hứa được gì về thiệt hại từ 15 xu trở lên khi trung bình là 20?

::: {.answers}
**Lời giải.** 1. Theo Markov, nhiều nhất là $\frac{10}{30}=\frac13$. Từ 10 đến 30 là 2 lần độ lệch chuẩn, nên theo Chebyshev, xác suất nhiều nhất là $\frac14$. Nếu thời gian ấy có phân phối mũ thì xác suất đúng là khoảng $0{,}05$. 2. Hai đầu đều cách 100 đúng 2 lần độ lệch chuẩn. Ít nhất $\frac34$ trọng lượng nằm hẳn ở giữa. 3. Vì cận trên của nó là $\frac{20}{15}$, lớn hơn 1. Mà thật vậy, thiệt hại có thể là 20 trong mọi trường hợp, và khi ấy xác suất là 1.
:::

## Ghi chú lịch sử

**Lời hứa ấy của ai?** Năm 1853, một công chức người Pháp là Irénée-Jules Bienaymé đã có bất đẳng thức thứ hai trong một bài viết về phương pháp bình phương tối thiểu. Pafnuty Chebyshev ở St Petersburg cũng chứng minh nó và công bố năm 1867, trong công trình về các giá trị trung bình. Hai người quen nhau, và Bienaymé từng dịch công trình của Chebyshev sang tiếng Pháp. Cũng trong năm 1867, bài cũ của Bienaymé được in lại. Andrei Markov, học trò của Chebyshev, gọi nó là "bất đẳng thức Chebyshev" trong một cuốn sách năm 1912, và cái tên ấy ở lại. Còn bất đẳng thức mang tên Markov thì được chính ông công bố năm 1900.

*Nguồn: MacTutor, Đại học St Andrews: Irénée-Jules Bienaymé; Earliest Known Uses of Some of the Words of Mathematics, các mục "Chebyshev's inequality" và "Markov's inequality".*
