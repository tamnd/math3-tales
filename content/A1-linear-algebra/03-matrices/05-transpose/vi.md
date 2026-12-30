---
title: Hai người thư ký
form: 2
quote: "Sáu con số thì tôi với ông ấy khớp nhau cả sáu. Thế không có nghĩa là tôi phải nói chuyện với ông ấy."
by: "Thầy ký coi kệ, nói với ngọn nến"
---

Ông Edmund làm gì cũng làm hai lần, thành ra ông có hai thư ký. Họ ngồi chung một bàn, mặt đối mặt, ở giữa là một ngọn nến và một lọ mực. Mỗi người giữ một cuốn sổ, mà cả hai cuốn đều ghi về cùng hai gói hàng. Cửa hàng bán một loại gói nhỏ và một loại gói lớn. Thầy ký coi kệ cần biết phải lấy mỗi kệ bao nhiêu. Thầy ký coi gói cần biết phải bỏ những gì vào mỗi gói.

Khi cô bé Alice và cậu bé Oliver đến trả chiếc hộp xì gà ông Edmund bỏ quên, hai thầy ký đã không nói với nhau câu nào từ bữa sáng.

| Sổ của thầy coi kệ | Gói nhỏ | Gói lớn |
|---|---:|---:|
| Trà | 1 | 2 |
| Đường | 2 | 3 |
| Nến | 0 | 4 |

| Sổ của thầy coi gói | Trà | Đường | Nến |
|---|---:|---:|---:|
| Gói nhỏ | 1 | 2 | 0 |
| Gói lớn | 2 | 3 | 4 |

"Sổ thầy ấy nằm nghiêng," thầy thứ nhất nói với ngọn nến. "Sổ thầy *ấy* mới nằm nghiêng," thầy thứ hai nói với lọ mực. Sáu con số thì y như nhau. Có cuốn nào sai không? Còn nếu không cuốn nào sai thì cần gì đến hai cuốn?

## Tấm gương đặt trên đường chéo

Không cuốn nào sai cả. Hàng trong cuốn này là cột trong cuốn kia. Alice lấy chiếc gương bỏ túi, đặt lên bảng thứ nhất, từ góc trên bên trái chéo xuống, đi qua những ô có số thứ tự hàng và số thứ tự cột bằng nhau. Đường chéo ấy gọi là **đường chéo chính**. Số nào nằm trên đường này thì ở yên. Các số còn lại đổi bên: số đang ở hàng 3, cột 2 chuyển sang hàng 2, cột 3.

Bảng mới gọi là **ma trận chuyển vị** của bảng cũ. Nếu ma trận ban đầu là $K$, ta viết $K^{\mathsf T}$, thêm một chữ T nhỏ:

$$K=\begin{pmatrix}1&2\\2&3\\0&4\end{pmatrix}\qquad K^{\mathsf T}=\begin{pmatrix}1&2&0\\2&3&4\end{pmatrix}$$

Bảng 3 hàng 2 cột thành bảng 2 hàng 3 cột. Chuyển vị hai lần thì bảng trở về như cũ. Thật ra ta đã gặp một cặp như thế: hai phép trượt ông Edmund tháo ra từ cỗ máy, một sang phải và một lên trên, là chuyển vị của nhau.

![Hình 1. Đường chéo chính đi qua số 1 và số 3, hai số này ở yên. Hàng của trà thành một cột, các hàng khác cũng vậy.](figs/01-vi.svg)

::: {.verse}
**Hai ông một ngọn nến**

| Hai ông thư ký ngồi chung
| Một bàn, một nến, mịt mùng khói đen.
| Ông này viết dọc đã quen,
| Ông kia ngang ngược lại khen mình tài.
| Đếm trà, đếm nến, đếm hoài,
| Đếm luôn cả chuột chạy ngoài cửa kho.
| Cộng xong đều khớp, hết lo,
| Rồi hai ông lại bày trò cãi nhau.
:::

## Bốn mươi mốt gói nhỏ

Xoay cái bảng lại, chỉ thế thôi sao? Oliver nghĩ phải còn gì hơn nữa. Sổ của thầy thứ nhất là một cỗ máy: đưa số gói vào thì ra số món cần lấy. Một đơn đặt 5 gói nhỏ và 2 gói lớn cho ra

$$\begin{pmatrix}1&2\\2&3\\0&4\end{pmatrix}\begin{pmatrix}5\\2\end{pmatrix}=\begin{pmatrix}9\\16\\8\end{pmatrix}$$

tức là 9 hộp trà, 16 túi đường và 8 cây nến. Cuốn thứ hai thì nhận trà, đường, nến rồi cho ra gói. Vậy đây hẳn là đường về, Oliver kết luận, là cái cần gạt TRỞ LẠI viết dưới dạng sổ. Cậu đưa 9, 16 và 8 vào bảng chuyển vị, chép kết quả ra phiếu rồi gửi cho người đóng gói.

Một tiếng sau, gói nhỏ chất đầy quầy, đầy cầu thang, và chất lên cả thầy coi kệ. Tờ phiếu ghi 41 gói nhỏ và 98 gói lớn.

![Hình 2. Đơn hàng đi qua bảng, rồi đi qua bảng chuyển vị, mà không về được chỗ cũ.](figs/02-vi.svg)

Sai ở đâu? Hãy xem số 41 từ đâu ra: $1\cdot9+2\cdot16+0\cdot8$. Nghĩa là lấy trà nhân với trà, đường nhân với đường. Muốn mở gói ra thì có ai đem hộp trà nhân với hộp trà bao giờ. Chuyển vị chỉ cho hàng và cột đổi chỗ, và thường thì đó không phải đường về. Muốn có nghịch đảo thì trước hết bảng phải vuông. Mà ngay cả khi bảng vuông, chuyển vị và nghịch đảo thường vẫn khác nhau: muốn xóa phép trượt sang phải thì phải trượt sang trái, chứ không phải trượt lên trên. Cũng có ngoại lệ. Phép quay một phần tư vòng có hai hàng $(0,-1)$ và $(1,0)$. Chuyển vị có hai hàng $(0,1)$ và $(-1,0)$, và đó đúng là phép quay ngược lại một phần tư vòng.

## Cuốn sổ thứ hai dùng để làm gì

Giáo sư Abel bảo hãy đưa vào cuốn sổ thứ hai một thứ khác. Ông gỡ bảng giá trên tường xuống. Một hộp trà giá 4 đồng xu, một túi đường 3 đồng, một cây nến 2 đồng. Gói nhỏ giá bao nhiêu? Một trà, hai đường, không có nến, tức là $4+6+0=10$. Gói lớn giá $8+9+8=25$. Muốn tính như vậy, ta phải biết mọi thứ nằm trong cùng một gói, và đó chính là một hàng trong cuốn sổ thứ hai:

$$\begin{pmatrix}1&2&0\\2&3&4\end{pmatrix}\begin{pmatrix}4\\3\\2\end{pmatrix}=\begin{pmatrix}10\\25\end{pmatrix}$$

Cuốn thứ nhất đổi số gói thành số món. Cuốn thứ hai đổi giá món thành giá gói. Các món đi một chiều, giá tiền đi chiều ngược lại, và cả hai chiều đều dùng chung sáu con số ấy.

Bây giờ hóa đơn có hai cách tính.

| Ai tính | Nhân những gì | Hóa đơn |
|---|---|---:|
| Thầy coi kệ | Số món với giá món: $9\cdot4+16\cdot3+8\cdot2$ | 100 |
| Thầy coi gói | Số gói với giá gói: $5\cdot10+2\cdot25$ | 100 |

![Hình 3. Phía trên, đơn hàng đổi thành số món. Phía dưới, giá món đổi thành giá gói. Hai đường cho cùng một hóa đơn.](figs/03-vi.svg)

Không thể khác được. Hai thầy cộng cùng một đống tiền. Một thầy đi dọc theo các kệ, thầy kia đi từ gói này sang gói khác.

Một hóa đơn như thế là một **tích vô hướng**, như ở Chương 1: nhân từng cặp số tương ứng rồi cộng lại. Nhờ chuyển vị, ta viết được tích ấy thành phép nhân ma trận. Một bộ số viết dọc là bảng có một cột, chuyển vị thì thành một hàng, và một hàng nhân một cột thì ra một số:

$$\begin{pmatrix}4&3&2\end{pmatrix}\begin{pmatrix}9\\16\\8\end{pmatrix}=4\cdot9+3\cdot16+2\cdot8=100$$

Nhớ giữ đúng thứ tự. Nếu lấy cột nhân hàng thì ra cả một bảng chín số, chứ không phải một số.

## Qua gương, thứ tự đảo ngược

Các gói hàng còn phải đem cân. Tấm thẻ treo cạnh cái cân cũng là một cỗ máy, đổi số món thành khối lượng và giá tiền. Nếu $K$ làm trước và tấm thẻ $C$ làm sau thì $CK$ cho ngay khối lượng và giá của từng loại gói:

$$CK=\begin{pmatrix}1&2&1\\4&3&2\end{pmatrix}\begin{pmatrix}1&2\\2&3\\0&4\end{pmatrix}=\begin{pmatrix}5&12\\10&25\end{pmatrix}$$

Thầy coi gói muốn có bảng này theo kiểu của mình, tức là bảng chuyển vị. Chuyển vị từng bảng rồi nhân với nhau có được không? Nếu giữ nguyên thứ tự, thầy sẽ được một bảng ba hàng ba cột, trong khi chỉ có hai loại gói. Cách đúng là

$$(CK)^{\mathsf T}=K^{\mathsf T}C^{\mathsf T}$$

và lý do nằm ngay trong từng con số.

Hãy xem số 25. Số ấy do hàng "giá tiền" của $C$ nhân với cột "gói lớn" của $K$. Trong phép nhân, hàng lấy từ bảng bên trái, cột lấy từ bảng bên phải. Sau khi chuyển vị, "gói lớn" thành hàng còn "giá tiền" thành cột. Vậy bây giờ bảng có "gói lớn" phải đứng bên trái, mà đó là $K^{\mathsf T}$.

![Hình 4. Số 25 trước và sau khi chuyển vị. Hàng đã thành cột, nên hai bảng đổi chỗ cho nhau.](figs/04-vi.svg)

Oliver vẫn ngồi giữa đống gói hàng. Đến đây cậu chợt hiểu vì sao hai hóa đơn phải bằng nhau mà không cần đếm đồng xu nào. Số món là $K\mathbf x$, trong đó $\mathbf x$ là đơn hàng, còn giá là $\mathbf p$. Thầy thứ nhất nhân số món với giá. Viết thành một hàng nhân một cột, đó là $(K\mathbf x)^{\mathsf T}\mathbf p$. Bây giờ áp dụng quy tắc cho tích $K\mathbf x$. Chuyển vị của tích này là $\mathbf x^{\mathsf T}K^{\mathsf T}$, vậy cũng hóa đơn ấy là $\mathbf x^{\mathsf T}K^{\mathsf T}\mathbf p$. Trong tích ba thừa số, ta được phép nhân hai thừa số cuối trước. $K^{\mathsf T}\mathbf p$ là giá của hai loại gói, 10 và 25, còn $\mathbf x^{\mathsf T}$ là hàng ghi 5 và 2. Nhân lại thì được hóa đơn của thầy thứ hai. Lần này Oliver đúng, và cậu đi báo cho từng thầy ký một.

## Những bảng giống hệt ảnh trong gương

Ngoài cửa hàng trong làng, ông Edmund còn một quầy ở cối xay và một quầy ở bến cảng. Hai thầy ký giữ một bảng ghi đường đi giữa ba nơi ấy, tính bằng ki-lô-mét.

| Từ, đến | Làng | Cối xay | Bến cảng |
|---|---:|---:|---:|
| Làng | 0 | 3 | 5 |
| Cối xay | 3 | 0 | 4 |
| Bến cảng | 5 | 4 | 0 |

Đây là trang duy nhất họ chưa từng cãi nhau. Đường đi dài bao nhiêu thì đường về dài bấy nhiêu, nên soi gương cũng chẳng có gì thay đổi: $R^{\mathsf T}=R$. Ma trận như thế gọi là **ma trận đối xứng**. Ma trận đối xứng phải vuông, nếu không thì chuyển vị xong đã khác cỡ. Giả sử bảng ghi thời gian đi bộ, mà cối xay lại nằm trên đồi, thì lúc lên lâu hơn lúc xuống, và hai thầy lại có chuyện để cãi.

![Hình 5. Đường đi và đường về dài như nhau. Hai ô cùng màu là cùng một con đường.](figs/05-vi.svg)

Nhân hai ma trận đối xứng thì chưa chắc được ma trận đối xứng, vì qua gương thứ tự bị đảo và $AB$ thành $BA$. Một phép kéo giãn và một phép lật cho thấy điều đó:

$$\begin{pmatrix}2&0\\0&1\end{pmatrix}\begin{pmatrix}0&1\\1&0\end{pmatrix}=\begin{pmatrix}0&2\\1&0\end{pmatrix}$$

Nhưng có một tích lúc nào cũng đối xứng, dù bắt đầu từ bảng nào: chuyển vị của bảng nhân với chính bảng ấy. Trong $(K^{\mathsf T}K)^{\mathsf T}$, hai thừa số đổi chỗ và mỗi thừa số được chuyển vị, nên cuối cùng lại ra $K^{\mathsf T}K$. Với hai loại gói hàng, ta có

$$K^{\mathsf T}K=\begin{pmatrix}5&8\\8&29\end{pmatrix}$$

Mỗi số ở đây là tích vô hướng của hai gói. Gói nhỏ với chính gói nhỏ cho $1\cdot1+2\cdot2+0\cdot0=5$, gói nhỏ với gói lớn cho $1\cdot2+2\cdot3+0\cdot4=8$. Hãy coi một gói là một mũi tên trong căn phòng. Mỗi hộp trà là một bước sang phải, mỗi túi đường là một bước tới trước, mỗi cây nến là một bước lên cao. Khi ấy 5 và 29 là bình phương độ dài của hai mũi tên, còn số 8 cho biết về góc giữa hai mũi tên. Ở Chương 1, cosin của góc bằng tích vô hướng chia cho hai độ dài. Ở đây là $\frac{8}{\sqrt5\,\sqrt{29}}\approx0{,}66$. Hai mũi tên cùng hướng thì cosin bằng 1, vuông góc thì cosin bằng 0, vậy hai gói hàng nằm đâu đó ở giữa. Nếu hai gói không có món nào chung thì ở chỗ số 8 sẽ là số 0, và hai mũi tên vuông góc.

Vậy cái bảng nhỏ này giữ được mọi độ dài và mọi góc. Ta sẽ cần đến bảng này ở Chương 11, khi đi tìm câu trả lời tốt nhất cho một hệ vô nghiệm.

![Hình 6. Hai gói hàng là hai mũi tên. Số 5 và số 29 trong bảng cho biết độ dài, thêm số 8 thì tính được cosin của góc giữa hai mũi tên.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ hai cuốn sổ đến cái bảng giống hệt ảnh của mình trong gương.](figs/07-vi.svg)

Không cuốn sổ nào sai, và cửa hàng cần cả hai: một cuốn cho món đi ra, một cuốn cho giá đi về. Ở những nơi lớn hơn nhiều cũng thế. Khi một chương trình máy tính học, các con số chạy tới qua các ma trận rồi cho ra câu trả lời. Nếu trả lời sai, chương trình phải tìm xem mỗi con số trên đường góp bao nhiêu vào lỗi ấy. Muốn vậy, chương trình đi ngược lại và nhân với các ma trận chuyển vị, như thầy ký thứ hai làm với giá tiền.

::: {.verse}
**Một trăm đồng xu**

| Sáng, trà ra khỏi cửa,
| Theo sau, nến với đường.
| Chiều, tiền về một bọc
| Kêu xủng xoẻng trong rương.
|
| Ông cộng từ kệ xuống,
| Ông cộng từ gói lên.
| Cùng ra một trăm chẵn,
| Giận tím cả hai bên.
:::

Ông Edmund muốn dứt điểm chuyện cãi vã này. Ông đã đặt làm một cỗ máy biết tính phải lấy mỗi kệ bao nhiêu, mà tính một lần cho cả hai làng, làng của ông và làng trên núi. Ngay chiều hôm ấy, xe chở máy đến, và Alice với Oliver đi theo xe về nhà kho gạch đỏ. Cỗ máy rộng hơn cửa. Phải làm sao với một ma trận không lọt qua cửa?

## Bí mật toán học

> **Ma trận chuyển vị** $A^{\mathsf T}$ của ma trận $A$ có các cột là các hàng của $A$. Nếu $A$ có $m$ hàng, $n$ cột thì $A^{\mathsf T}$ có $n$ hàng, $m$ cột, và $(A^{\mathsf T})^{\mathsf T}=A$.
>
> **Tích vô hướng:** với hai cột $\mathbf x$ và $\mathbf y$ có cùng số phần tử, $\mathbf x\cdot\mathbf y=\mathbf x^{\mathsf T}\mathbf y$.
>
> **Tích ma trận:** $(AB)^{\mathsf T}=B^{\mathsf T}A^{\mathsf T}$, thứ tự bị đảo ngược. Vì thế $(A\mathbf x)\cdot\mathbf p=\mathbf x\cdot(A^{\mathsf T}\mathbf p)$.
>
> **Ma trận đối xứng:** ma trận vuông có $A^{\mathsf T}=A$. Với mọi ma trận $A$, tích $A^{\mathsf T}A$ là ma trận đối xứng, và các số trong đó là tích vô hướng của các cột của $A$.
>
> **Khác với nghịch đảo:** nói chung $A^{\mathsf T}$ không xóa được việc của $A$.

Chữ T viết trên cao không phải là số mũ. Chữ ấy bảo ta lật bảng qua đường chéo chính. Dấu chấm giữa hai bộ số nghĩa là "nhân từng cặp rồi cộng". Có thể đọc $\mathbf x$ là đơn hàng và $\mathbf p$ là bảng giá.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chuyển vị $A^{\mathsf T}$ | Hai cuốn sổ, một cuốn nằm nghiêng | Đổi hàng thành cột |
| $(A\mathbf x)\cdot\mathbf p=\mathbf x\cdot(A^{\mathsf T}\mathbf p)$ | Món đi ra, giá đi về | Tính một hóa đơn theo hai cách |
| $\mathbf x^{\mathsf T}\mathbf y$ | Một hàng giá, một cột số món | Viết tích vô hướng thành tích ma trận |
| $(AB)^{\mathsf T}=B^{\mathsf T}A^{\mathsf T}$ | "Giá tiền" trước là hàng, giờ là cột | Chuyển vị một tích cho đúng |
| Ma trận đối xứng | Đường đi và đường về dài như nhau | Ghi khoảng cách và những gì có tính hai chiều |
| $A^{\mathsf T}A$ | Hai gói hàng có gì chung | Đọc độ dài và góc từ một bảng |

## Thử nghĩ xem

1. Hãy viết ma trận chuyển vị của $\begin{pmatrix}1&0&2\\3&-1&4\end{pmatrix}$. Những số nào ở yên?
2. Cỗ máy $\begin{pmatrix}2&1\\1&1\end{pmatrix}$ đối xứng, và ma trận nghịch đảo là $\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$ cũng đối xứng. Có phải ma trận đối xứng khả nghịch nào cũng vậy không?
3. Oliver muốn tách $\begin{pmatrix}1&4\\2&3\end{pmatrix}$ thành tổng của một bảng đối xứng và một bảng mà khi chuyển vị thì mọi số đổi dấu. Có làm được không?

::: {.answers}
**Đáp án.** 1. $\begin{pmatrix}1&3\\0&-1\\2&4\end{pmatrix}$. Các số trên đường chéo chính ở yên, đó là 1 và $-1$. 2. Phải. Lấy $AA^{-1}=I$ rồi chuyển vị cả hai vế. Thứ tự bị đảo, còn $I$ đối xứng, nên $(A^{-1})^{\mathsf T}A^{\mathsf T}=I$. Nghĩa là chuyển vị của nghịch đảo xóa được việc của $A^{\mathsf T}$. Nếu $A^{\mathsf T}=A$ thì ma trận này xóa được việc của $A$, vậy chính là $A^{-1}$. 3. Được. Ở hai ô có số 4 và 2, bảng thứ nhất nhận số trung bình là 3, bảng thứ hai nhận phần còn lại là 1 và $-1$: $\begin{pmatrix}1&3\\3&3\end{pmatrix}+\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. Trên đường chéo chính của bảng thứ hai phải là số 0, vì chỉ số 0 mới bằng số đối của chính nó.
:::

## Ghi chú lịch sử

**Ô chữ trên bức tường đỏ.** Năm 1868, ở Cirencester nước Anh, người ta tìm thấy một mảnh vữa tường sơn đỏ. Vào thế kỷ thứ hai, ai đó đã vạch lên đấy năm từ La-tinh, từ này dưới từ kia: ROTAS, OPERA, TENET, AREPO, SATOR. Có thể hiểu đại khái là "Người gieo hạt Arepo cẩn thận giữ những bánh xe". Cái tên Arepo thì chưa ai gặp ở nơi nào khác. Ô chữ ấy còn được tìm thấy ở Pompeii. Đọc theo hàng hay đọc theo cột thì vẫn là năm từ đó. Người học toán sẽ bảo bảng chữ này đối xứng, và hai thầy ký có thể ngồi đọc chung mà không cãi nhau.

*Nguồn: Roman Inscriptions of Britain, RIB 2447.20.*
