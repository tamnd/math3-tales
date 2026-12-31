---
title: Trung bình của bình phương
form: 2
quote: "Mưa đá không làm vỡ tấm kính trung bình. Nó làm vỡ tấm to và tấm nhỏ, còn tôi thì phải vác tất cả."
by: "Bác thợ lắp kính, nói về hóa đơn của mình"
---

Bác thợ lắp kính tính một xu cho mỗi gang vuông kính. (Một gang là bề rộng của bàn tay xòe.) Tấm kính nào của bác cũng hình vuông, tấm nhỏ có cạnh 1 gang, tấm lớn có cạnh 3 gang. Mưa đá làm vỡ hai loại thường xuyên như nhau. Vậy trung bình một tấm kính vỡ tốn bao nhiêu tiền?

"Cạnh trung bình là 2 gang," người thư ký thứ nhất nói. "Tấm kính cạnh 2 có 4 gang vuông. Bốn xu!"

"Tấm nhỏ tốn 1 xu, tấm lớn tốn 9 xu," người thư ký thứ hai nói. "Trung bình của 1 và 9 là 5. Năm xu!"

Cả hai đều tính không sai phép nào, và cả hai đều lấy trung bình với bình phương, chỉ khác thứ tự. Trên bàn là hóa đơn cho một tấm nhỏ và một tấm lớn. Bác thợ đã cắt 1 và 9 gang vuông kính, cả thảy 10, nên bác đòi 10 xu cho hai tấm, chứ không phải 8.

![Hình 1. Ở trên là hai tấm kính thật, 1 và 9 gang vuông. Ở dưới là hai tấm có cạnh trung bình, loại chưa ai đặt mua.](figs/01-vi.svg)

Vậy người thứ hai đúng, và điều này ta đã biết từ truyện 4.4: muốn có trung bình của một giá trị mới, phải tính giá trị mới trong từng trường hợp rồi mới cân. Người thứ nhất đã tính *bình phương của trung bình*, trong khi cái cần tìm là *trung bình của bình phương*. Câu hỏi là lỗi ấy có luôn lệch về một phía không. Anh ra số quá nhỏ, hay đó chỉ là xui?

## Một bước lên, một bước xuống

Riêng với bình phương, ta đã chứng minh được ngay. Ở truyện 4.5, ta thấy phương sai bằng trung bình của bình phương trừ đi bình phương của trung bình. Chính phương sai cũng là trung bình của những bình phương, nên không bao giờ âm. Do đó trung bình của bình phương không bao giờ là số nhỏ hơn. Với các tấm kính, hiệu là $5-4=1$, và đó đúng là phương sai: cả hai cạnh đều cách 2 một gang.

Nhưng như thế mới chỉ biết là *có* chuyện ấy. Giá tiền cho thấy vì sao. Bắt đầu từ cạnh 2, giá 4. Thêm một gang, giá tăng 5 xu, lên 9. Bớt một gang, giá chỉ giảm 3 xu, xuống 1. Đi lên được nhiều hơn đi xuống mất. Nếu một nửa số tấm đi lên, một nửa đi xuống thì giá trung bình cao hơn 4 đúng $\frac12\cdot5-\frac12\cdot3=1$ xu.

Đường cong giá tiền cũng cho thấy điều này. Nó cong như một cái bát.

![Hình 2. Đường cong của bình phương. Trung bình của hai giá nằm giữa đoạn thẳng, ở độ cao 5, còn đường cong ngay bên dưới chỉ cao 4.](figs/02-vi.svg)

Hãy đánh dấu hai tấm kính thật trên đường cong rồi kẻ đoạn thẳng nối chúng. Điểm giữa của đoạn thẳng là trung bình của cả hai: cạnh 2, giá 5. Ngay bên dưới là đường cong, ở độ cao 4. Khi đường cong là một cái bát, đoạn thẳng nối hai điểm bất kỳ của nó không bao giờ nằm dưới đường cong. Đường cong như thế gọi là **lồi**. (Cẩn thận: vài sách phổ thông cũ gọi ngược lại, đồ thị cong như cái bát thì gọi là "lõm". Ở đây ta gọi theo cách của bậc đại học.)

## Chiếc gậy dưới đáy bát

Nếu có ba loại kính, hay một trăm loại, hay cạnh có thể là số bất kỳ thì sao? Khi ấy một đoạn thẳng nối hai điểm không còn đủ. Ta cần một thứ dùng được cho mọi quả cân cùng lúc, và đó là một chiếc gậy.

Hãy áp một chiếc gậy thẳng vào bát từ phía dưới, sao cho nó chạm đường cong đúng ở chỗ trung bình. Gậy phải dốc bao nhiêu? Với bình phương và trung bình 2, đi sang trái một gang thì giá giảm 3, đi sang phải một gang thì giá tăng 5. Thử đi nửa gang thôi: giá giảm từ 4 xuống $2{,}25$, tính ra $3{,}5$ cho mỗi gang, và tăng lên $6{,}25$, tính ra $4{,}5$ cho mỗi gang. Với một phần mười gang, hai số là $3{,}9$ và $4{,}1$. Chỉ có một độ dốc nằm giữa tất cả các số ấy, đó là 4.

Vậy chiếc gậy là đường thẳng $4x-4$. Cứ mỗi gang nó lên thêm 4, và tại 2 nó cao 4, bằng đường cong. Ở mọi chỗ khác, đường cong nằm cao hơn, vì

$$x^2-(4x-4)=(x-2)^2\ge0$$

![Hình 3. Chiếc gậy chạm bát ở chỗ trung bình. Mọi quả cân trên bát đều nằm trên gậy hoặc cao hơn gậy.](figs/03-vi.svg)

Bây giờ hãy thay mỗi giá trên bát bằng giá trên gậy. Không giá nào lớn lên, nên trung bình cũng không lớn lên. Mà với đường thẳng thì trung bình rất dễ, như ta đã biết từ truyện 4.4: trung bình của $4X-4$ là $4\cdot2-4=4$, tức là độ cao của gậy ở chỗ trung bình. Đúng chỗ ấy gậy chạm bát. Vậy ta có:

**độ cao của bát ở chỗ trung bình = trung bình trên gậy, và số này không vượt quá trung bình trên bát.**

| Cạnh | Trên bát | Trên gậy | Bát cao hơn gậy |
|---|---:|---:|---:|
| 1 | 1 | 0 | 1 |
| 3 | 9 | 8 | 1 |
| Trung bình | 5 | 4 | 1 |

Cách nghĩ này không hề hỏi có bao nhiêu quả cân, cũng không hỏi đó là móc treo hay tấm ván. Nó chỉ cần một chiếc gậy, và cái bát nào cũng có gậy ở mọi điểm nằm giữa hai đầu. Với bình phương, ta đã tìm được một độ dốc nằm giữa các số bên trái, 3 và $3{,}9$, và các số bên phải, $4{,}1$ và 5. Với cái bát nào cũng vậy: từ một điểm của bát, đoạn nối sang trái không bao giờ dốc hơn đoạn nối sang phải. Nếu dốc hơn thì điểm ấy sẽ nằm trên đoạn thẳng nối hai đầu kia, và đường cong không còn là cái bát. Vậy ở giữa luôn còn chỗ cho một độ dốc. Đây là **bất đẳng thức Jensen**:

$$\varphi(\mathbb{E}[X])\le\mathbb{E}[\varphi(X)]\qquad\text{khi }\varphi\text{ là hàm lồi}$$

(Ký hiệu $\varphi$ là chữ f của người Hy Lạp, đọc là "phi". Nó thay cho đường cong.)

Khi nào hai vế bằng nhau? Chỉ khi toàn bộ trọng lượng nằm trên gậy. Nếu bác thợ tính giá theo đường thẳng $3x+2$ thì tấm nhỏ tốn 5 xu, tấm lớn 11 xu, trung bình là 8, mà cạnh trung bình cũng cho $3\cdot2+2=8$. Với bình phương, bát và gậy chỉ chạm nhau ở một chỗ, nên muốn bằng nhau thì chỉ được có một giá trị duy nhất, độ lệch chuẩn bằng 0.

::: {.verse}
**Cái bát và chiếc gậy**

| Hai cân trên vách bát cao,
| Điểm thăng bằng chẳng chạm vào bát đâu.
| Gậy kề dưới đáy bát sâu,
| Chạm riêng một điểm, trước sau nằm ngoài.
|
| Úp đi, bát hóa quả đồi,
| Điểm thăng bằng lại xuống ngồi phía trong.
| Trước khi tính, ngắm đường cong:
| Bên nào lớn, cứ nhìn xong hãy bàn.
:::

## Bác đưa thư và cơn gió

"Tôi thì liên quan gì đến kính?" bác đưa thư hỏi. "Tôi đi bộ." Mỗi vòng đưa thư dài 12 ki-lô-mét. Xuôi gió, bác đi 6 ki-lô-mét một giờ, ngược gió thì 3. Hai trường hợp thường xuyên như nhau. Tốc độ trung bình là $4{,}5$, và ông Edmund đã tính rằng thời gian trung bình phải là $\frac{12}{4{,}5}$ giờ, tức 2 giờ 40 phút. Nhiều năm nay ông vẫn phàn nàn là bác đưa thư chậm.

Nhưng ngày thuận gió thì một vòng mất 2 giờ, ngày ngược gió mất 4 giờ, trung bình là 3 giờ. Vậy bác đưa thư chưa bao giờ chậm. Ông Edmund đã tính thời gian ở tốc độ trung bình, mà số ấy không phải là thời gian trung bình.

Đường cong $\frac{12}x$ cũng là một cái bát, miễn là $x$ lớn hơn 0, và ta chứng tỏ được điều này bằng những chiếc gậy. Đường thẳng $\frac{24}m-\frac{12x}{m^2}$ chạm đường cong ở tốc độ $m$, và đường cong không bao giờ nằm dưới nó:

$$\frac{12}x-\Bigl(\frac{24}m-\frac{12x}{m^2}\Bigr)=\frac{12(x-m)^2}{m^2x}\ge0$$

Vì thế, gió thổi thế nào đi nữa, thời gian ở tốc độ trung bình cũng không bao giờ nhiều hơn thời gian trung bình. Ông Edmund thôi phàn nàn về bưu điện, được gần một tuần.

![Hình 4. Thời gian đi một vòng theo tốc độ. Thời gian trung bình là 3 giờ, còn đường cong ở tốc độ trung bình thấp hơn.](figs/04-vi.svg)

Nếu đường cong là một ngọn đồi thì mọi thứ lật ngược lại, và chiếc gậy gác ở trên. Căn bậc hai là một ngọn đồi như thế. Hai tấm kính diện tích 1 và 9 có diện tích trung bình là 5, và tấm kính có diện tích ấy có cạnh $\sqrt5\approx2{,}24$. Nhưng cạnh trung bình chỉ là 2.

| Đại lượng | Hình dáng | Đường cong ở chỗ trung bình, $\varphi(\mathbb{E}[X])$ | Trung bình trên đường cong, $\mathbb{E}[\varphi(X)]$ |
|---|---|---:|---:|
| Giá theo cạnh: 1; 3 | cái bát | 4 | 5 |
| Thời gian theo tốc độ: 3; 6 | cái bát | $2\frac23$ | 3 |
| Giá $3x+2$: 1; 3 | đường thẳng | 8 | 8 |
| Cạnh theo diện tích: 1; 9 | ngọn đồi | $\approx2{,}24$ | 2 |

Nếu quên mất bên nào lớn hơn, bạn không cần học thuộc. Hãy lấy bình phương và hai giá trị $-1$ và $1$. Trung bình là 0, bình phương của nó là 0. Trung bình của các bình phương là 1. Với cái bát, trung bình trên đường cong là số lớn hơn.

## Đã là bát thì phải là bát ở mọi chỗ

Còn một điều kiện nữa rất dễ bỏ sót. Hãy lấy lập phương $x^3$, về bên phải nó càng lúc càng dốc. Với 1 và 3, trung bình là 2, lập phương của 2 là 8, còn trung bình của 1 và 27 là 14. Nó cư xử như một cái bát. Với $-1$ và $-3$, trung bình là $-2$, lập phương là $-8$, còn trung bình của $-1$ và $-27$ là $-14$. Lần này trung bình trên đường cong lại là số *nhỏ hơn*! Ở bên trái số 0, lập phương là một ngọn đồi. Vậy đường cong phải là cái bát trên cả một khoảng chứa mọi giá trị, chứ chỉ nhìn quanh chỗ trung bình là chưa đủ.

![Hình 5. Lập phương là ngọn đồi ở bên trái và cái bát ở bên phải, nên đoạn thẳng nằm dưới nó hoặc nằm trên nó.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ cuộc cãi nhau về hóa đơn tới chiếc gậy dưới đáy bát.](figs/06-vi.svg)

Bác thợ nhận đủ 10 xu, còn người thư ký thứ nhất nhận một lời khuyên: trung bình thì để sau cùng.

Với thư từ, ông Edmund cũng muốn tính cho đúng phép, nên ông ngồi vào một bài toán mới. Trung bình một lá thư nằm trong túi bác đưa thư bao nhiêu buổi sáng? Ông có bảng ghi số ngày và xác suất, ông nhân từng số ngày với xác suất của nó rồi cộng lại, và sau một giờ thì ra kết quả. "Tôi không nhân gì cả," bác đưa thư nói. "Sáng nào tôi cũng đếm số thư còn lại trong túi. Cuối cùng tôi cộng các số ấy." Bác chỉ mất ba phút, và ra cùng một số. Sao chỉ đếm những lá còn lại mà cũng ra trung bình?

## Bí mật toán học

> Hàm $\varphi$ gọi là **lồi** trên một khoảng nếu đoạn thẳng nối hai điểm bất kỳ của đồ thị trên khoảng ấy không bao giờ nằm thấp hơn đồ thị.
>
> **Bất đẳng thức Jensen:** cho $\varphi$ lồi trên một khoảng mở chứa mọi giá trị của biến ngẫu nhiên $X$, và cho $X$ cùng $\varphi(X)$ đều có kỳ vọng (trung bình) hữu hạn. Khi đó
>
> $$\varphi(\mathbb{E}[X])\le\mathbb{E}[\varphi(X)]$$
>
> Với ngọn đồi (hàm **lõm**), dấu bất đẳng thức đổi chiều.
>
> **Ví dụ:**
>
> $$(\mathbb{E}[X])^2\le\mathbb{E}[X^2]\qquad\frac1{\mathbb{E}[X]}\le\mathbb{E}\Bigl[\frac1X\Bigr]\ \text{khi }X>0$$

Với cái bát, giá trị của đường cong ở chỗ trung bình không vượt quá trung bình trên đường cong. Ví dụ thứ nhất nhắc lại rằng phương sai không bao giờ âm. Ví dụ thứ hai là của bác đưa thư.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trung bình để sau cùng | Hóa đơn của bác thợ lắp kính | Tính trước rồi mới cân |
| Hàm lồi | Cái bát nằm dưới một đoạn thẳng | Thấy sai số nghiêng về đâu |
| Bất đẳng thức Jensen | Chiếc gậy chạm bát ở chỗ trung bình | Một lý do cho bao nhiêu quả cân cũng được |
| Hàm lõm | Cái bát úp ngược | Chiều ngược lại |
| Thử với $-1$ và $1$ | 0 nhỏ hơn 1 | Tìm lại chiều khi đã quên |

## Thử nghĩ xem

1. Bốn giá trị 1, 2, 3, 4 có xác suất bằng nhau. Hãy tính bình phương của trung bình và trung bình của các bình phương. Hiệu của chúng có tên là gì?
2. Đường cong $\lvert x\rvert$ bị gãy góc ở 0. Những chiếc gậy nào chạm nó từ dưới lên ở đó? Với những biến ngẫu nhiên nào thì $\lvert\mathbb{E}[X]\rvert$ và $\mathbb{E}[\lvert X\rvert]$ bằng nhau?
3. Một biến ngẫu nhiên luôn lớn hơn 0, và có người tính $\mathbb{E}\bigl[\frac1X\bigr]$ bằng $\frac1{\mathbb{E}[X]}$. Kết quả ấy quá lớn hay quá nhỏ? Khi nào thì đúng?

::: {.answers}
**Lời giải.** 1. Trung bình là $2{,}5$, bình phương của nó là $6{,}25$. Trung bình của 1, 4, 9, 16 là $7{,}5$. Hiệu là $1{,}25$, chính là phương sai. 2. Mọi chiếc gậy đi qua chỗ gãy và có độ dốc từ $-1$ đến $1$. Hai số bằng nhau nếu toàn bộ trọng lượng nằm về một phía của 0 (hoặc ở 0), vì khi ấy nó nằm trên một cánh thẳng của đường cong. 3. Quá nhỏ, hoặc cùng lắm là bằng, vì $\frac1x$ là cái bát khi $x>0$. Kết quả chỉ đúng nếu $X$ hầu chắc chắn chỉ có một giá trị.
:::

## Ghi chú lịch sử

**Làm toán sau giờ làm việc.** Johan Jensen sinh năm 1859 ở Nakskov, Đan Mạch, và chưa bao giờ có một vị trí ở trường đại học. Từ năm 1881 ông làm cho công ty điện thoại ở Copenhagen, và từ năm 1890 ông đứng đầu bộ phận kỹ thuật của công ty. Ông làm toán trong thời gian rảnh. Năm 1905 ông công bố một bài bằng tiếng Đan Mạch về các hàm lồi và các giá trị trung bình, năm 1906 là một bài bằng tiếng Pháp. Trong đó ông chỉ ra rằng nhiều bất đẳng thức cũ giữa các loại trung bình là trường hợp riêng của một bất đẳng thức duy nhất, ngày nay mang tên ông.

*Nguồn: MacTutor, Đại học St Andrews: Johan Ludwig William Valdemar Jensen; Earliest Known Uses of Some of the Words of Mathematics, mục "Jensen's inequality".*
