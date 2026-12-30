---
title: Vector riêng trong ngăn kéo bếp
form: 2
quote: "Lượt nào tôi cũng thua, mà đậu của tôi vẫn còn nguyên."
by: "Chậu thứ hai, hai mươi lăm hạt"
---

Gian bếp của căn nhà gạch đỏ có một ngăn kéo từ lễ Phục sinh đến giờ chưa ai đóng lại được. Trong đó có một chiếc tất cũ, một cây bút dạ, một túi đậu khô, ít dây buộc và một cái thìa không biết của ai. Giáo sư Abel bảo đấy là phòng thí nghiệm đầy đủ nhất thị trấn. Ngăn kéo ấy có ba thí nghiệm, sau đó là mười câu đố. Thí nghiệm đầu tiên chỉ cần một cây bút chì, khỏi cần rửa tay.

## Phòng thí nghiệm

### Thí nghiệm 1. Tìm những đường được giữ nguyên

Đây là năm cỗ máy. Mũi tên màu xanh đi vào, mũi tên màu cam đi ra. Hãy xoay mũi tên xanh cho đến khi mũi tên cam nằm trên cùng một đường thẳng với nó. Thế là bạn đã tìm được một vector riêng. Trị riêng hiện ra dưới hình, và một nét đứt đánh dấu đường thẳng ấy.

Trước khi chạm vào thứ gì, hãy đoán thử: cỗ máy này có mấy đường thẳng như thế?

::: {.play #rubber-sheet}
![](figs/play-still-vi.svg)

**Tấm cao su.** Hãy chọn một cỗ máy, đoán số đường thẳng của nó, rồi xoay mũi tên xanh để đi tìm. Nút "Thêm một lượt" cho mũi tên cam vào máy lần nữa. Làm trên giấy: vẽ hai trục đông và bắc, chọn một mũi tên $(x;y)$, rồi vẽ bên cạnh mũi tên đi ra theo bảng dưới đây. Trước hết hãy thử tám hướng của la bàn: đông, đông bắc, bắc, cứ thế đi hết một vòng. Sau đó thử thêm vài hướng ở giữa. Hình vẽ cho thấy bản đồ cao su với mũi tên $(1;\ 0{,}5)$ lúc đầu.
:::

| Cỗ máy | Biến $(x;y)$ thành |
|---|---|
| Bản đồ cao su | $(2x+y;\ x+2y)$ |
| Máy xô nghiêng | $(x+y;\ y)$ |
| Tấm gương | $(x;\ -y)$ |
| Máy ép lệch | $(2x;\ x+y)$ |
| Quay một phần tư vòng | $(-y;\ x)$ |

Khi đã tìm hết các đường thẳng, hãy xem kỹ thêm ba điều. Hai đường thẳng của máy ép lệch có vuông góc với nhau không? Trong gương, mũi tên chỉ thẳng lên trên đi ra thế nào, và có được tính không? Còn ở bản đồ cao su, cứ bấm mãi nút "Thêm một lượt" thì mũi tên về đến đâu? Lời giải nằm ở cuối phần câu đố.

### Thí nghiệm 2. Chiếc tất

Cần có một chiếc tất cũ và mỏng, một cây bút dạ, một cái đĩa, một cây thước, và một người cầm giúp đầu bên kia.

1. Trải chiếc tất nằm phẳng trên bàn, chưa kéo. Đặt đĩa lên và vẽ một vòng tròn quanh mép, tất hẹp thì dùng cái cốc. Đánh dấu tâm, rồi từ tâm vẽ tám mũi tên ra đến vòng tròn, như nan hoa bánh xe.
2. Bây giờ mỗi người cầm một đầu và kéo, chậm và đều tay. Vòng tròn dài ra.
3. Những mũi tên nào vẫn chỉ hướng cũ? Những mũi tên nào ngả đi, và ngả về phía nào?

![Hình 1. Chiếc tất trước và sau khi kéo, nếu chiều dài gấp 1,5 lần và chiều rộng còn 0,8 lần. Nét đứt là hướng cũ của các mũi tên xanh.](figs/01-vi.svg)

Mũi tên dọc theo chiều kéo chỉ dài ra, mũi tên vuông góc với chiều kéo chỉ ngắn lại. Bốn mũi tên kia ngả về chiều kéo. Vậy chiếc tất có hai đường được giữ nguyên, và bạn đo được hai trị riêng: lấy độ dài mới chia cho độ dài cũ. Trong hình, một mũi tên dài 8 cm thành 12 cm theo chiều kéo và thành 6,4 cm theo chiều vuông góc. Hai trị riêng là $12:8=1{,}5$ và $6{,}4:8=0{,}8$. Muốn viết ma trận, ta cần hai trục. Trục thứ nhất chạy theo chiều kéo, trục thứ hai vuông góc với chiều kéo. Khi đó ma trận là

$$A=\begin{pmatrix}1{,}5&0\\0&0{,}8\end{pmatrix}$$

Số đo của bạn sẽ khác. Dùng hai con số ấy đoán thử một điều bạn chưa đo. Mũi tên nghiêng $45^\circ$ đi từ $(1;1)$ đến $(1{,}5;\ 0{,}8)$, tức là chỉ còn nghiêng $28^\circ$. Hãy kéo lại lần nữa và so với vết bút trên vải.

Quy luật này không đúng hoàn toàn. Ở gần chỗ tay nắm, tất dúm lại thành nếp và giãn theo kiểu khác. Ma trận chỉ mô tả được phép kéo giãn đều như nhau ở mọi chỗ, vì thế hãy vẽ vòng tròn ở giữa.

### Thí nghiệm 3. Ba chậu đậu

Cần có ba cái chậu, một túi đậu khô và một tờ giấy. Bỏ vào mỗi chậu 25 hạt. Mỗi lượt làm như sau:

- Chậu thứ nhất: đếm số hạt, cứ năm hạt thì thêm một hạt.
- Chậu thứ hai: không làm gì.
- Chậu thứ ba: đếm số hạt, cứ năm hạt thì bớt một hạt.

Nếu số hạt không chia hết cho năm thì cứ chia, rồi làm tròn đến hạt gần nhất. Với 43 hạt, $43:5=8{,}6$, nên thêm chín hạt và được 52 hạt. Theo bạn, sau sáu lượt mỗi chậu có bao nhiêu hạt? Hãy che cái bảng lại và viết ra điều bạn đoán trước khi bắt đầu.

| Lượt | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Chậu thứ nhất, nhân 1,2 | 25 | 30 | 36 | 43 | 52 | 62 | 74 |
| Chậu thứ hai, nhân 1 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| Chậu thứ ba, nhân 0,8 | 25 | 20 | 16 | 13 | 10 | 8 | 6 |

![Hình 2. Số hạt đậu trong ba chậu sau mỗi lượt.](figs/02-vi.svg)

Ba chậu gộp lại là một mũi tên có ba số, còn mỗi lượt là một cỗ máy có các trị riêng $1{,}2$; $1$ và $0{,}8$. Trị riêng lớn hơn $1$ thì phần ấy tăng lên, bằng $1$ thì giữ nguyên, còn dương mà nhỏ hơn $1$ thì phần ấy lụi dần. (Đậu thật thì phải làm tròn, nên khi chỉ còn vài hạt, chậu không vơi thêm nữa: hai hạt thì chẳng bớt được một phần năm.) Lúc đầu chậu thứ nhất có 33 % tổng số đậu, sau sáu lượt đã có 70 %. Nếu bạn đủ kiên nhẫn và đủ đậu, tỷ lệ ấy sẽ gần 100 % bao nhiêu cũng được, dù chẳng ai lấy của chậu thứ hai hạt nào. Đó là phương pháp lũy thừa làm bằng đậu.

Bây giờ làm lại từ đầu, nhưng để trống chậu thứ nhất. Chẳng có hạt nào thì cũng chẳng thêm được hạt nào, nên chậu ấy trống mãi. Lần này chậu thứ hai thắng, với trị riêng $1$. Phần nào vắng mặt lúc đầu thì không bao giờ xuất hiện.

## Câu đố

Năm câu đầu ngắn. Với các câu 6, 7 và 8, hãy mở sẵn các mục 8.4, 8.6 và 8.7, còn với câu 10 là mục 8.8.

1. Một cỗ máy nhân số phía đông với $3$ và nhân số phía bắc với $-2$. Trong các mũi tên $(1;0)$, $(0;1)$ và $(1;1)$, mũi tên nào là vector riêng, và trị riêng là bao nhiêu?
2. Một cỗ máy có hai hàng $(4;1)$ và $(2;3)$. Hãy thử các mũi tên $(1;1)$, $(1;0)$ và $(1;-2)$.
3. Trên tấm biển của một cỗ máy hai hàng chỉ còn đọc được vết $7$ và định thức $10$. Hãy tìm các trị riêng.
4. Một cỗ máy có hai hàng $(5;1)$ và $(0;5)$. Cỗ máy có bao nhiêu vector riêng độc lập tuyến tính? Có chéo hóa được không?
5. Một cỗ máy hai hàng có trị riêng kép $4$ và chéo hóa được. Đó là cỗ máy nào?
6. Cho $(2;-1)$ đi qua cỗ máy ở câu 2 ba lần. Hãy tách mũi tên thành các vector riêng trước, để khỏi phải dùng đến ma trận.
7. Một cỗ máy có hai hàng $(1;-1)$ và $(1;1)$. Cỗ máy kéo giãn bao nhiêu lần và quay một góc bao nhiêu? Sau tám lượt, $(1;0)$ thành mũi tên nào?
8. Một dãy số bắt đầu bằng $1;3$, và mỗi số tiếp theo bằng ba lần số vừa rồi trừ đi hai lần số trước đó. Hãy tìm công thức.
9. Có một cỗ máy mà dùng hai lần cũng cho kết quả y như dùng một lần. Trị riêng của cỗ máy ấy có thể là những số nào?
10. Một cỗ máy khóa kín có các trị riêng $2$ và $-3$. Phương pháp lũy thừa tìm ra số nào, và trên đường đi mũi tên làm gì? Làm sao tìm được số kia mà không phải mở máy?

::: {.answers}
**Lời giải.** Trước hết là ba câu hỏi của thí nghiệm 1, cùng tất cả các đường thẳng.

- Bản đồ cao su giữ nguyên hai đường: đường $45^\circ$ với $\lambda=3$ và đường $-45^\circ$ với $\lambda=1$. Nút "Thêm một lượt" đưa mũi tên về đường $45^\circ$, trừ khi bạn xuất phát đúng trên đường kia.
- Máy xô nghiêng chỉ giữ nguyên đường đông tây, với $\lambda=1$.
- Tấm gương giữ nguyên đường đông tây với $\lambda=1$ và đường bắc nam với $\lambda=-1$. Mũi tên chỉ lên trên đi ra thì quay ngược đầu, nhưng vẫn trên đường thẳng của mình, nên được tính.
- Máy ép lệch giữ nguyên đường $45^\circ$ với $\lambda=2$ và đường bắc nam với $\lambda=1$. Hai đường này không vuông góc.
- Phép quay một phần tư vòng không giữ nguyên đường nào.

Còn đây là các câu đố.

1. $(1;0)$ với trị riêng $3$ và $(0;1)$ với trị riêng $-2$. Mũi tên $(1;1)$ đi đến $(3;-2)$ nên không phải vector riêng.
2. $(1;1)$ đi đến $(5;5)$, vậy $\lambda=5$. $(1;-2)$ đi đến $(2;-4)$, vậy $\lambda=2$. $(1;0)$ đi đến $(4;2)$ và đã đổi phương.
3. Hai số có tổng $7$ và tích $10$ là $5$ và $2$.
4. Chỉ một: $(1;0)$, cùng các bội của nó. Cần có hai, nên cỗ máy không chéo hóa được.
5. Cỗ máy chéo hóa được nên có hai vector riêng độc lập, cả hai đều ứng với trị riêng $4$. Mũi tên nào cũng là tổng của một phần dọc theo vector này và một phần dọc theo vector kia, mà phần nào cũng dài gấp bốn. Vậy mũi tên nào cũng dài gấp bốn. Hai hàng của ma trận là $(4;0)$ và $(0;4)$.
6. $(2;-1)=(1;1)+(1;-2)$. Sau ba lượt ta được $125\,(1;1)+8\,(1;-2)=(133;109)$.
7. Các trị riêng là $1\pm i$. Cỗ máy kéo giãn $\sqrt2$ lần và quay $45^\circ$. Tám lần $45^\circ$ là trọn một vòng, và $(\sqrt2)^8=16$, nên mũi tên là $(16;0)$.
8. Phương trình $\lambda^2-3\lambda+2=0$ có nghiệm $1$ và $2$. Dãy số là $1;3;7;15;31;\dots$, và $a_k=2^{k+1}-1$ nếu đếm từ $k=0$.
9. Lấy một vector riêng, $A\mathbf v=\lambda\mathbf v$. Một lượt cho $\lambda\mathbf v$, hai lượt cho $\lambda^2\mathbf v$. Hai kết quả ấy phải như nhau, mà $\mathbf v$ khác vector $\mathbf 0$, nên $\lambda^2=\lambda$. Chỉ có $0$ và $1$ thỏa mãn. Bóng giữa trưa có cả hai.
10. Phương pháp tìm ra $-3$, vì $3$ lớn hơn $2$, còn dấu thì không tính. Mỗi lượt mũi tên lại quay ngược đầu, còn đường thẳng của mũi tên thì dừng dần. Muốn tìm số kia, hãy lấy mũi tên đi ra cộng với hai lần mũi tên đi vào. Đó là cỗ máy $A+2I$, có các trị riêng $4$ và $-1$. Bây giờ $4$ thắng, và $4-2=2$.
:::

## Sổ tay của cả chương

![Hình 3. Tám câu chuyện liên quan với nhau thế nào. Ở giữa là câu hỏi quyết định ta đi vào chuyện nào trong ba chuyện bên dưới.](figs/03-vi.svg)

| Mục | Câu hỏi | Trả lời |
|---|---|---|
| 8.1 Vector riêng và trị riêng | Có mũi tên nào giữ nguyên đường thẳng của mình không? | $A\mathbf v=\lambda\mathbf v$ với $\mathbf v\ne\mathbf 0$ |
| 8.2 Đa thức đặc trưng | Tìm các trị riêng bằng cách nào? | Giải $\det(\lambda I-A)=0$ |
| 8.3 Không gian riêng | Một trị riêng có bao nhiêu vector riêng? | Mọi nghiệm của $(A-\lambda I)\mathbf v=\mathbf 0$, ít nhất là cả một đường thẳng |
| 8.4 Chéo hóa | Nhìn theo các vector riêng, cỗ máy làm gì? | Mỗi vector riêng một phép nhân, $A=PDP^{-1}$ |
| 8.5 Các bội | Khi nào không có dạng ấy? | Khi số vector riêng độc lập của một trị riêng nhỏ hơn bội của trị riêng ấy |
| 8.6 Trị riêng phức | Nếu mọi mũi tên đều quay thì sao? | $a\pm bi$ cho số lần kéo giãn $r$ và góc quay $\theta$ |
| 8.7 Hệ thức truy hồi | Tháng thứ 100 sẽ có bao nhiêu? | Lũy thừa của các trị riêng, trộn theo khởi đầu |
| 8.8 Phương pháp lũy thừa | Nếu không biết ma trận, hoặc ma trận quá lớn? | Cho kết quả vào lại cho đến khi đường thẳng dừng hẳn |

::: {.verse}
**Trong ngăn kéo có gì**

| Mở ngăn, định kiếm cái thìa,
|     Lại vơ được mũi tên kia nằm chờ.
| Tìm dây, gặp chiếc tất xơ,
|     Kéo dài, tên ngả, trơ trơ hai đường.
| Hai con số giữ hai phương,
|     Nhân hai phép, đã tỏ tường máy này.
| Thiếu đường thì gọi $k$ ngay,
|     Không còn đường, để $i$ quay mấy vòng.
| Canh trên bếp nguội, sắp đông,
|     Thìa thì vẫn mất, đứng trông cái nồi.
:::

## Cánh cửa tiếp theo

Đếm xong hạt đậu cuối cùng thì trời đã tối, Oliver và cô bé Alice trèo lên tháp đồng hồ. Từ trên đỉnh nhìn xuống thấy ba quảng trường, mỗi nơi một ngọn đèn. Cứ mỗi giờ, khi chuông điểm, một nửa số người ở mỗi quảng trường đứng lại, nửa kia đi sang quảng trường kế tiếp. Không ai đến thêm, cũng không ai bỏ đi.

![Hình 4. Ba quảng trường, và chỗ đứng của 800 người nếu lúc đầu tất cả đều ở quảng trường thứ nhất.](figs/04-vi.svg)

Oliver muốn dõi theo một ông xách va li, và lạc mất ông ta ngay. Alice không để ý đến từng người. Cô đếm xem mỗi quảng trường có bao nhiêu người, viết ba con số ấy vào một mũi tên, và thấy rằng cứ mỗi giờ, chiếc đồng hồ lại làm đúng một việc với mũi tên. Lại là một cỗ máy, bên trong có những số $\tfrac12$. Và cô biết ngay một mũi tên mà cỗ máy này sẽ để yên: ở mỗi quảng trường một phần ba số người.

Đám đông có dừng lại ở mức ấy không, kể cả khi ban đầu tất cả đứng chung một ngọn đèn? Chuyện gì xảy ra trong một thành phố mà giờ nào cũng chạy cùng một cỗ máy?
