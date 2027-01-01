---
title: Bàn thử của người báo hiệu
form: 2
quote: "Dùng xong, xin để máy sai y như cũ."
by: "Tờ giấy dán trên cỗ máy tính, nét chữ của bác Gilmirk"
---

Thang máy đi lên rồi, trong buồng báo hiệu dư ra một cái ghế. Bác Gilmirk đã dọn quang mặt bàn. Trên đó có cỗ máy tính, một cuộn giấy nến, hai cốc đậu và một viên xúc xắc ai để quên. Còn bác thì ngồi uống trà, không giúp gì cả. Bác bảo có hỏng thì ta làm lại từ đầu.

## Phòng thí nghiệm

### 1. Món nào lên thang trước?

Trước giếng thang máy có sáu món hàng: một chiếc bánh xe $1170$ ki-lô-gam, hai hộp $14$ và ba hộp $4$. Thang chở được $1200$. Máy cộng lần lượt từng món, và sau mỗi lần cộng nó chỉ giữ ba chữ số: dưới $1000$ thì số nguyên nào cũng hiện được, từ $1000$ trở lên thì chỉ còn hàng chục, gặp số $5$ thì làm tròn lên. Thứ tự là do bạn chọn.

::: {.play #load-order}
![](figs/01-vi.svg)

**Máy có cho chuyến hàng này đi lên không? Đổi thứ tự thì có gì khác?** Hãy đoán trước đã. Rồi xếp hàng lên thang theo vài cách, mỗi lần ghi lại con số cuối cùng trong ô kính.

Làm trên giấy: viết sáu số cân lên sáu mẩu giấy, xáo lên rồi xếp thành một hàng. Cộng lần lượt từng số. Hễ tổng từ $1000$ trở lên thì làm tròn đến hàng chục gần nhất, rồi cộng tiếp bằng số đã làm tròn. Với thứ tự $14;\,1170;\,4;\,4;\,14;\,4$, ô kính lần lượt hiện $14$, $1180$, $1180$, $1180$, $1190$, $1190$. Hãy thử ít nhất bốn thứ tự, mỗi lần đặt bánh xe vào một chỗ khác.
:::

Con số cuối cùng phụ thuộc vào điều gì? Có tất cả $60$ thứ tự khác nhau, nhưng chẳng ai phải thử hết. Lời giải nằm dưới phần câu đố.

### 2. Hai lần xoay tờ giấy nến

Trong chuyện về cái chuông, một tấm biển được tháo thành phép quay $Q$ và tam giác $R$, rồi lắp lại theo thứ tự ngược. Việc ấy làm bằng tay được. Bạn cần giấy kẻ ô, giấy nến, một cái ghim và một cây bút chì. Lấy tấm biển

$$A=\begin{pmatrix}3&1\\4&3\end{pmatrix}.$$

Vẽ hai trục lên giấy kẻ ô, mỗi đơn vị dài $1$ xăng-ti-mét. Đặt giấy nến lên trên, ghim nó ở gốc tọa độ, rồi chấm lên đó hai cột của tấm biển, tức là hai điểm $(3;4)$ và $(1;3)$. Bây giờ xoay giấy nến theo chiều kim đồng hồ cho đến khi điểm thứ nhất nằm trên trục bên phải. Xem hai điểm đang ở đâu.

![Hình 1. Lần xoay thứ nhất. Điểm (3; 4) tới (5; 0), và kéo điểm (1; 3) theo tới (3; 1).](figs/02-vi.svg)

Chúng ở $(5;0)$ và $(3;1)$. Viết thành hai cột, đó là tam giác $R$, có hai hàng là $(5;3)$ và $(0;1)$. Trong tích thứ hai, $RQ$, phép quay đứng bên phải. Ở đó nó gặp các hàng của $R$, vì ta nhân hàng với cột. Vậy lần xoay thứ hai dùng một tờ giấy nến mới, và lần này chấm hai *hàng* ấy, $(5;3)$ và $(0;1)$. Xoay đúng góc như lúc nãy, vẫn theo chiều kim đồng hồ. Hai điểm sẽ nằm ở khoảng $(5{,}4;\,-2{,}2)$ và $(0{,}8;\,0{,}6)$. Đó là hai hàng của tấm biển mới $RQ$.

![Hình 2. Lần xoay thứ hai, cùng một góc. Hai hàng của tam giác biến thành hai hàng của tấm biển mới.](figs/03-vi.svg)

Vậy một vòng của thuật toán QR là hai lần xoay bằng nhau, một lần cho các cột, một lần cho các hàng. Con số ở góc dưới bên trái lúc đầu là $4$, giờ còn $0{,}8$. Nếu làm tiếp với tấm biển mới thì chẳng mấy chốc bút chì phải gọt thật nhọn:

| Vòng | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Góc dưới bên trái | 4 | 0,8 | 0,134 | 0,026 | 0,005 |

Trên đường chéo, $5{,}4$ và $0{,}6$ đi dần về hai trị riêng $5$ và $1$. Về lâu dài, mỗi vòng làm con số ở góc nhỏ đi khoảng năm lần, vì tỉ số của hai trị riêng là $\frac15$.

### 3. Hai cái cốc bao che cho nhau

Bạn cần đậu trắng, đậu nâu, một cái bát và một viên xúc xắc. Không có cốc thì cứ bày các phần đậu thành hai hàng trên bàn. Trong hai cốc, đậu được chia thành từng phần nhỏ, và quy tắc là mỗi phần có hai hạt trắng và một hạt nâu. Nhưng có người đã làm nhầm. Ở cốc thứ nhất, mỗi phần có *ba* hạt trắng và một hạt nâu. Ở cốc thứ hai, mỗi phần có *một* hạt trắng và một hạt nâu.

Ai lấy mỗi cốc một phần thì được $4$ hạt trắng và $2$ hạt nâu, và quy tắc trông như vẫn đúng. Hai lỗi đã bù cho nhau. Vậy hãy để xúc xắc quyết định lấy bao nhiêu phần. Gieo một lần cho mỗi cốc, đổ các phần ấy vào bát, đếm số hạt trắng, rồi trừ đi hai lần số hạt nâu. Nếu còn lại $0$ thì bạn đã bị lừa.

![Hình 3. Hai cái cốc sai ngược nhau. Lấy mỗi bên một phần thì chẳng ai nhận ra gì.](figs/04-vi.svg)

Chẳng hạn gieo được $4$ và $2$ thì có $3\cdot4+1\cdot2=14$ hạt trắng và $4+2=6$ hạt nâu, còn lại $14-12=2$. Thế là bạn bắt được quả tang. Trong $36$ lần thử, bạn sẽ bị lừa chừng mấy lần? Hãy đoán trước khi gieo, rồi rủ một người bạn cùng đếm. Lời giải nằm dưới phần câu đố.

## Câu đố

Hai câu đầu chưa cần đến bút chì. Câu 7 dùng phép đếm ở Chương 2. Câu 8 đi qua cả tập sách, và ý (b) cần đa thức tối tiểu ở Chương 5 cùng cầu thang ở Chương 6.

1. Từ $100$ đến $999$, cỗ máy ba chữ số hiện được bao nhiêu số? Còn từ $1000$ đến $9990$?
2. Cho máy tính $(4+1000)-1000$ và $4+(1000-1000)$. Nó hiện gì? Có phải phép trừ gây ra sai số không?
3. Với câu hỏi $3x=1$, máy trả lời $0{,}333$. Hãy tìm hai câu hỏi ở gần câu này mà câu trả lời ấy là đúng hoàn toàn.
4. Sau bức tường có một cỗ máy đối xứng với một triệu mặt số. Có người biết rằng nó chỉ có hai trị riêng là $2$ và $7$. Bạn đẩy $\mathbf b$ vào, rồi câu đáp nào ra cũng lại được đẩy vào. Phải nghe mấy câu đáp thì bạn tự tính được mọi câu còn lại?
5. Hãy làm một vòng QR cho $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ với phép dịch $3$: bớt $3$ trên đường chéo, xoay hai lần, rồi cộng $3$ trở lại. Con số ở góc ra sao? Sao người ta không làm thế mãi?
6. Một bát thử với xúc xắc để lọt một quy tắc sai với xác suất nhiều nhất là $\frac16$. Cần bao nhiêu bát để xác suất ấy nhỏ hơn một phần triệu?
7. Số Tám, cỗ máy cũ có tám mặt số, sau một nhịp còn giữ $6$ phương, và từ nhịp thứ ba trở đi thì giữ $4$ phương. Trong nhịp đầu nó quên bao nhiêu phương? Nó có tới được mọi nơi không? Và nếu nó là một chiếc cối xay, chạy liên tục không theo nhịp, thì nó quên gì?
8. Trong năm câu sau đây, lấy từ cả tập này, có hai câu sai. Câu nào? (a) Trên số phức, mỗi cỗ máy của một không gian hữu hạn chiều, số chiều lớn hơn $0$, đều có một vector riêng. (b) Hai tấm biển có cùng đa thức đặc trưng và cùng đa thức tối tiểu thì là cùng một cỗ máy. (c) Một tấm biển và chuyển vị của nó có cùng hạng. (d) Sửa tấm biển một phần vạn thì các trị riêng của nó đổi nhiều nhất là khoảng một phần vạn. (e) Một tấm biển thực đối xứng có các trục vuông góc với nhau.

::: {.answers}
**Lời giải.**

*Sáu món hàng.* Tổng đúng là $1210$, nên cái chốt sẽ giữ chặt thang lại. Máy có nhận ra hay không thì chỉ phụ thuộc vào chỗ của bánh xe: nếu nó lên thứ nhất hoặc thứ hai thì cuối cùng ô kính hiện $1190$, lên thứ ba hoặc thứ tư thì hiện $1200$, lên thứ năm hoặc sau cùng thì hiện $1210$. Vậy khi máy hiện $1190$ hay $1200$, chuông vẫn rung cho một chuyến hàng quá nặng. Hộp nào lên sau bánh xe cũng bị mất $4$ ki-lô-gam: hộp $4$ biến mất hẳn, hộp $14$ chỉ được tính là $10$. Ngay lúc cộng bánh xe, máy cũng làm tròn. Nếu trước đó có một hộp $14$ thì $1184$ thành $1180$, còn nếu có cả hai hộp $14$ thì $1198$ thành $1200$.

*Hai cái cốc.* Mỗi phần từ cốc thứ nhất thừa một hạt trắng, mỗi phần từ cốc thứ hai thiếu một hạt trắng. Vậy số còn lại là số gieo lần đầu trừ số gieo lần sau, và bạn bị lừa khi hai lần ra cùng một số. Trung bình có $6$ trong $36$ lần như thế. Xác suất là $\frac16$, vừa đúng chặn trên trong chuyện nồi canh. Thử hai bát liên tiếp thì còn $\frac1{36}$.

1. Lần nào cũng $900$ số. Ở khoảng đầu, đó là mọi số nguyên. Ở khoảng sau, cứ mười số thì máy chỉ hiện được một.
2. Lần đầu hiện $0$, lần sau hiện $4$. Cả hai lần, phép trừ $1000-1000$ đều đúng hoàn toàn. Số $4$ đã mất từ trước, lúc $1004$ biến thành $1000$.
3. Một câu là $3x=0{,}999$. Câu kia là $ax=1$ với $a=\frac{1}{0{,}333}$, khoảng $3{,}003$.
4. Một câu. Cỗ máy đối xứng có một cơ sở gồm các vector riêng, nên trong đa thức tối tiểu của nó mỗi trị riêng chỉ có mặt một lần. Đa thức ấy là $(t-2)(t-7)=t^2-9t+14$, nên $A^2\mathbf b=9A\mathbf b-14\,\mathbf b$. Biết cú đẩy và câu đáp đầu tiên là biết mọi câu đáp về sau.
5. Chỉ sau một vòng, con số ở góc bằng đúng $0$, và tấm biển là $\begin{pmatrix}1&0\\0&3\end{pmatrix}$. Được như vậy vì $3$ là một trị riêng: khi ấy hàng cuối của tam giác bằng $0$. Nhưng thế thì phải biết trị riêng trước khi đi tìm nó. Ta chỉ đoán được thôi, mỗi vòng đoán khá hơn một chút.
6. Tám bát. $6^7=279\,936$ thì chưa đủ, còn $6^8=1\,679\,616$ thì đủ.
7. Hai phương, vì $8-6=2$. Vậy nó không tới được mọi nơi, chỉ tới được một không gian có số chiều bằng $6$. Nếu là cối xay thì nó không quên gì, vì $e^{tA}$ lúc nào cũng cho chạy lùi được.
8. Câu (b) và câu (d). Với (b): hai tấm biển bốn nhân bốn cùng có $t^2$ và $t^4$ vẫn có thể có hai bộ cầu thang khác nhau, $2;2$ và $2;1;1$. Với (d): thay số $0$ trong $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ bằng $0{,}0001$ thì các trị riêng là $1{,}01$ và $0{,}99$. Góc của tấm biển nhích đi một phần vạn, còn trị riêng nhích đi một phần trăm.
:::

## Sổ tay của cả chương

| Câu hỏi | Chương này trả lời | Khi nào phải cẩn thận |
|---|---|---|
| Máy làm mất gì? | Mỗi bước nhiều nhất một phần $u$ của kết quả | Nhiều lần hụt nhỏ cùng chiều sẽ dồn lại |
| Khi nào một kết quả là tốt? | Khi nó đúng hoàn toàn cho một câu hỏi ở gần câu của ta | Số điều kiện lớn thì kết quả ấy vẫn có thể ở xa |
| Giải hệ phương trình ra sao? | Khử, và đưa số lớn nhất của cột lên trên làm phần tử trụ | Các số có thể lớn lên, dù ít khi |
| Tìm trị riêng ra sao? | Đưa về dạng Hessenberg, rồi làm các vòng QR có phép dịch | Muốn gần bao nhiêu cũng được, nhưng hiếm khi tới hẳn |
| Tấm biển lớn quá thì sao? | Gõ, rồi gọt sạch từng câu đáp | Một cú đẩy có thể bỏ sót một phương |
| Có được nhờ đến may rủi không? | Được, nếu thêm vài bát dự phòng | Xác suất cao chưa phải là chứng minh, nên phải thử lại kết quả |
| Qua cửa kế tiếp thì điều gì còn đúng? | Điều nào tìm thấy ở đó thứ mà lý do của nó cần | Phép chia và số mặt số hữu hạn |

::: {.verse}
**Gần đúng là được**

| Máy ba bánh số khiêm nhường,
| Món nào quá nhỏ, dọc đường rơi ra.
| Trước tiên, hỏi máy bỏ qua
| Bao nhiêu món nhỏ, lệch xa mấy rồi.
|
| Số nào lệch một chút thôi,
| Chẳng sao, miễn máy trả lời phân minh:
| Cách nơi đúng của chính mình
| Nhiều là mấy bước, thật tình nói ra.
:::

## Cánh cửa tiếp theo

Tập này không còn cánh cửa nào nữa. Cho nên tối hôm ấy, bác Gilmirk mở quyển sổ của thang máy. Trong đó, chuyến nào cũng có ghi bao nhiêu ki-lô-gam đã đi lên. Chuyến vừa rồi thì bác quên cân. Oliver mang theo một tấm thẻ, giáo sư mang một cái hũ, còn Alice mang quyển sổ tay, mà quyển ấy trông nặng lắm. Bác nghĩ xem trong đó có những gì. Rồi bác viết cho mỗi gian một dòng.

| Gian | Thứ được mang lên |
|---|---|
| 1. Nhà kho | Bộ số, đa thức và máy cùng theo tám điều luật, và một con số cho biết không gian lớn chừng nào |
| 2. Gian nồi hơi | Ta có thể hẹn nhau quên đi một phương. Phần bị quên và phần đi ra hợp lại thành tất cả |
| 3. Bức tường đồng hồ đo | Đứng ngoài vẫn hỏi được. Hàng và cột đếm ra cùng một hạng |
| 4. Gian cửa chống cháy | Phòng nào lo việc phòng nấy thì đóng cửa lại được, và những số $0$ trên tấm biển cho thấy điều đó |
| 5. Phòng vẽ | Máy nào cũng có một đa thức tối tiểu, đa thức bậc nhỏ nhất đưa mọi cú đẩy về $0$, và các thừa số của nó tìm ra các phòng |
| 6. Gác mái | Chỗ nào thiếu mũi tên thì có cầu thang, và ta đếm chúng theo từng nhịp |
| 7. Cánh cửa sắt | Hai tấm biển có phải là cùng một cỗ máy không, điều ấy phân định được mà chẳng cần nghiệm nào |
| 8. Bàn đo | Với số phức, phải lấy liên hợp ở một bên thì độ dài mới còn là độ dài |
| 9. Xưởng tiện | Trên số phức, cỗ máy có các trục vuông góc khi và chỉ khi nó đổi chỗ được với toán tử liên hợp của nó |
| 10. Cái nền | Tấm biển dùng để đo thì đổi theo cách riêng, và số dấu cộng của nó không đổi |
| 11. Quầy ghép cặp | Tensor là một bảng các cặp, và một thừa số được chuyển từ trái sang phải |
| 12. Phòng bưu kiện | Định thức cho biết mọi thể tích lớn lên bao nhiêu lần, và mỗi lần đổi chỗ thì nó đổi dấu |
| 13. Căn phòng dội tiếng | Một con số cho biết cú đẩy xấu nhất lớn lên bao nhiêu, một con số khác cho biết âm thanh tắt ra sao |
| 14. Buồng báo hiệu | Một kết quả đã làm tròn là tốt nếu nó đúng hoàn toàn cho một câu hỏi ở gần câu của ta |

Bác đọc lại một lượt. Ngần ấy gian mà có mười bốn dòng, bác nghĩ, thế thì không đúng hẳn. Nhưng gần đúng là được. Còn nếu có dòng nào bạn đọc mà chưa thấy gì, thì bạn biết phải xuống thang ở gian nào rồi đấy.

![Hình 4. Cái cân trong trí tưởng tượng của bác Gilmirk: bên trái là quyển sổ tay, bên phải là cái hũ và tấm thẻ.](figs/05-vi.svg)

Bác tắt đèn. Trong bóng tối vẫn là những tiếng quen thuộc: hơi nước xì, một giọt nước rơi, và tít dưới sâu là Số Tám, vừa bị ai gõ cho một cú. Rồi có tiếng chuông, mà không phải chuông của bác. Đó là cái chuông ở trên miệng giếng. Trên ấy có người muốn xuống.
