---
title: Đậu thật, xu thật
form: 2
quote: "Bánh kếp này không phải để ăn mà để đo. Quý khách nào đói xin mời đo bánh mì nướng."
by: "Mẩu giấy dán trên cửa bếp khách sạn"
---

Bảy giờ sáng, căn bếp của khách sạn đã ấm. Ông Bodmur bày sẵn mọi thứ trên chiếc bàn dài: một đồng xu, một túi đậu khô, một cái khay nướng, một cái cốc đựng mười mẩu giấy và một chiếc bánh kếp. Đồng xu vừa được tìm thấy dưới gầm tủ phòng số $4$. Con cọp giấy tựa vào lọ đường, sáng nay được nghỉ.

Suốt tám buổi tối, cô bé Alice và cậu bạn Oliver đã để một cái máy đóng vai may rủi. Hôm nay đến lượt đồ thật, và việc gì bạn cũng có thể làm ngay trên bàn nhà mình. Chỗ nào bài viết nói "một buổi sáng", các con số vẫn lấy từ cái máy, với giờ trên đồng hồ làm số khởi đầu: $700$, $745$ và $800$. Nhờ vậy ai cũng kiểm tra lại được. Số của bạn sẽ khác.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: một tờ giấy bịa trong đầu

Bạn cần hai tờ giấy, một cây bút chì và một đồng xu. Trên tờ thứ nhất, hãy viết một trăm lần tung mà không dùng đồng xu, N là ngửa, S là sấp, sao cho thật giống thật. Cứ từ từ mà viết. Sau đó mới tung đồng xu một trăm lần và ghi kết quả lên tờ thứ hai.

Trước khi đếm, bạn hãy đoán cho từng tờ: chuỗi dài nhất gồm những chữ giống nhau dài bao nhiêu?

Oliver cũng bịa một tờ, và tối qua cậu đã học được đôi điều. Cậu đếm số mặt ngửa, còn cẩn thận để đừng ra đúng $50$.

| | Tờ của Oliver | Tung thật, một buổi sáng | Tờ trung thực thường thế nào |
|---|---:|---:|---|
| Số mặt ngửa | 49 | 50 | 50, xê dịch chừng 5 |
| Số lần đổi từ chữ này sang chữ sau | 65 | 42 | 49,5, xê dịch chừng 5 |
| Chuỗi dài nhất gồm những chữ giống nhau | 4 | 8 | từ 5 đến 9 ở 885 trên 1000 tờ |

"Xê dịch chừng" trong bảng này là một lần độ lệch thường gặp. Số mặt ngửa của Oliver thì ổn, nhưng số lần đổi dư ra hơn ba lần độ lệch thường gặp. Còn chuỗi dài nhất thì tính được chính xác, chẳng cần máy cũng chẳng cần xu.

![Hình 1. Trong 1000 tờ trung thực, mỗi tờ 100 lần tung, bao nhiêu tờ có chuỗi dài nhất như thế. Hiếm khi chuỗi dài nhất chỉ có bốn chữ trở xuống: 28 trên 1000 tờ.](figs/01-vi.svg)

Bây giờ hãy trộn hai tờ rồi đưa cho một người bạn, đừng nói gì cả. Người ấy không biết gì về đồng xu, chỉ có một quy tắc đã định từ trước: tờ nào có chuỗi dài hơn thì tờ ấy là thật. Nếu chơi với cả nhà, quy tắc ấy đoán đúng được bao nhiêu lần?

### Thí nghiệm thứ hai: chiếc bánh kếp rộng bao nhiêu?

Hình tròn thì có công thức. Chiếc bánh kếp bị ai đó lật bằng cái nĩa thì không. Khay của ông Bodmur dài $30$ xăngtimét, rộng $20$ xăngtimét, vậy diện tích là $600$ xăngtimét vuông. Bạn lót một tờ giấy vào khay, đặt bánh lên, lấy bút chì vẽ theo mép bánh rồi trả bánh về đĩa. Ta chỉ cần đường viền.

Nếu ném đậu bằng tay, bàn tay sẽ có những chỗ ưa thích. Vì vậy hãy để cái cốc chọn. Trong cốc có mười mẩu giấy ghi các chữ số từ $0$ đến $9$. Rút một mẩu, đọc, bỏ lại vào cốc rồi lắc. Hai chữ số đầu cho biết hạt đậu nằm cách mép trái bao nhiêu phần trăm chiều dài, hai chữ số sau cho biết hạt đậu nằm sâu bao nhiêu phần trăm chiều rộng. Đặt một trăm hạt đậu như thế. Tỉ lệ số hạt nằm trong đường viền, nhân với $600$, là một ước lượng cho diện tích.

*Cũng với một trăm hạt đậu ấy, có cách nào tốt hơn không?* Alice kẻ tờ giấy thành mười cột và mười hàng. Thế là có $100$ ô nhỏ, mỗi ô $3$ nhân $2$ xăngtimét. Mỗi ô nhận đúng một hạt đậu, và cái cốc chỉ chọn vị trí trong ô: một chữ số theo chiều ngang, một chữ số theo chiều sâu.

![Hình 2. Đường viền chiếc bánh kếp trong khay. Bên trái là 100 hạt đậu để tự do, bên phải mỗi ô một hạt.](figs/02-vi.svg)

| Một buổi sáng, 100 hạt đậu | Để tự do | Mỗi ô một hạt |
|---|---:|---:|
| Số hạt nằm trong đường viền | 40 | 39 |
| Diện tích, xăngtimét vuông | 240 | 234 |
| Độ lệch thường gặp của cách làm | 30 | 12 |

Đường viền của Alice được vẽ theo một quy tắc, nên diện tích thật tính được: $257$. Sáng hôm ấy cả hai cách đều ra thiếu, và đậu để tự do còn gần hơn một chút. "Thế thì bắt đầu lại với số khác đi," Oliver nói. Alice lắc đầu, vì ai cứ bắt đầu lại cho đến khi vừa ý thì chỉ đo được điều mình thích. Một buổi sáng không cho biết cách nào tốt hơn. Dòng cuối của bảng mới cho biết. Dòng ấy được tính từ đường viền thật, và có lý do của nó. Ô nào nằm hẳn bên trong thì hạt đậu luôn trúng, ô nào nằm hẳn bên ngoài thì không bao giờ trúng. May rủi chỉ còn chen vào được ở $29$ ô có mép bánh chạy qua. Với đậu để tự do, may rủi chen vào cả một trăm hạt.

Với chiếc bánh của bạn thì bạn không biết diện tích thật. Bạn có thể vẽ lên giấy kẻ ô mà đếm, hoặc rán một chiếc thật tròn rồi dùng công thức.

### Thí nghiệm thứ ba: hai mươi hàng rào

Buổi tối thứ sáu, ông Bodmur muốn biết trong bao nhiêu lượt thì bát sữa bị uống hết. Một lượt là ba đêm. Đêm đầu tiên, con cọp ở khu vườn với xác suất $\frac25$. Sau một đêm ở khu vườn, cọp ở lại đó với xác suất $\frac12$. Từ chốn khác, cọp đến khu vườn với xác suất $\frac13$. Nếu cọp ở khu vườn ít nhất một trong ba đêm thì sữa hết. Xác suất thật là $\frac{11}{15}=0{,}733$.

Mấy mẩu giấy trong cốc cũng đóng được vai ấy. Đêm đầu tiên, $0,1,2,3$ là khu vườn. Sau một đêm ở khu vườn, $0,1,2,3,4$ là khu vườn. Sau một đêm ở chốn khác, $1,2,3$ là khu vườn, từ $4$ đến $9$ là chốn khác, còn gặp $0$ thì rút lại. Một trăm lượt như thế cho một trung bình và một hàng rào quanh trung bình ấy, xê dịch về mỗi bên $1{,}96$ lần độ lệch thường gặp của trung bình. Hàng rào là tốt nếu xác suất thật nằm bên trong.

*Bây giờ mỗi hàng rào được dựng từ số lượt gấp bốn. Trong hai mươi hàng rào, số hàng rào trượt khỏi xác suất thật có ít đi không?* Hãy quyết định trước khi đọc tiếp.

::: {.play #twenty-fences}
![Hình 3. Hai mươi hàng rào, mỗi hàng rào từ 100 lượt, với số khởi đầu 700. Đường thẳng đứng ở 11/15.](figs/03-vi.svg)

Trên giấy: hãy đếm trong hình xem có bao nhiêu hàng rào không chạm vào đường thẳng đứng. Sau đó ghi lại dự đoán của bạn cho hai mươi hàng rào từ 400 lượt, và cho hai mươi hàng rào từ 1600 lượt. Kết quả của cái máy nằm ở phần "Lời giải", sau các câu đố.
:::

## Câu đố

1. Một bánh xe có bảy răng, số khởi đầu là $1$. Một cái máy nhân với $3$, một cái máy khác nhân với $2$. Sau bao nhiêu vòng quay thì mỗi máy trở lại số $1$? Bạn sẽ chọn máy nào?
2. Có hai chiếc va li đang được mang lên phòng. Mỗi chiếc mất từ $0$ đến $12$ phút, khoảng nào dài như nhau thì xác suất như nhau, và hai chiếc độc lập với nhau. Vị khách đợi đến khi cả hai đã lên tới nơi. Oliver lấy hai số công bằng rồi chọn thời gian muộn hơn. Làm thế nào để có thời gian ấy chỉ từ một số công bằng? Hãy thử với $u=0{,}49$.
3. Một số công bằng có thể gieo hai con xúc xắc cùng lúc không? Hãy thử với $u=0{,}7712$.
4. Ba chốn có các xác suất $\frac12$, $\frac13$ và $\frac16$. Lấy ba sợi mì Ý dài bằng nhau, hãy chia sao cho mỗi sợi nhiều nhất hai chốn dùng chung. (Muốn tô màu thì đã có nước xốt cà chua.)
5. Cái cốc bị đổ, mèo tha mất mấy mẩu giấy. Bạn chỉ còn một con xúc xắc bình thường. Làm thế nào để được các chữ số từ $0$ đến $9$ với xác suất như nhau? Trung bình mỗi chữ số tốn bao nhiêu lần gieo?
6. Một tách trà lệch sang phải và lệch về phía sau, hai độ lệch ấy độc lập, và đều theo ngọn đồi có trung bình $0$, độ lệch thường gặp $1$ milimét. Trong $1000$ tách, bao nhiêu tách cách điểm giữa hơn $2$ milimét, đồng thời nằm ở phía bên phải và phía sau? Bạn có thể dùng $e^{-2}=0{,}135$.
7. Một hành lang chỉ có hai phòng, thẻ chìa khóa nặng $1$ và $3$. Vị khách giấy đi theo quy tắc của buổi tối thứ bảy. Để đỡ tốn giấy, Oliver chỉ ghi số phòng khi vị khách đổi phòng. Cậu được những tỉ lệ nào, và tỉ lệ đúng là bao nhiêu?
8. Một cái máy trung thực phải qua hai mươi phép thử độc lập. Mỗi phép thử bắt nhầm máy trung thực $5$ lần trong $100$. Xác suất để có ít nhất một phép thử bắt nhầm là bao nhiêu?
9. Oliver tung một đồng xu công bằng cho đến khi lần đầu tiên số mặt ngửa nhiều hơn số mặt sấp. Khi ấy cậu dừng lại và ghi tỉ lệ mặt ngửa. Cậu làm như vậy trong rất nhiều buổi sáng. Trung bình của các tỉ lệ ấy có gần $\frac12$ không?

::: {.answers}
**Lời giải.**

1. Nhân với $3$ thì được $1,3,2,6,4,5$ rồi lại $1$, tức là sau sáu vòng quay. Nhân với $2$ thì được $1,2,4$ và trở lại sau ba vòng. Máy thứ nhất đi qua hết các số từ $1$ đến $6$, vậy nếu cần một cái máy nhỏ như thế thì hãy chọn máy ấy. Không máy nào hiện được số $0$, vì đã đến $0$ thì không ra khỏi được nữa.
2. Cả hai chiếc đến trong vòng $t$ phút với xác suất $\frac t{12}\cdot\frac t{12}$, vì chúng độc lập. Đó chính là đường cong, và ta đọc ngược: từ $\left(\frac t{12}\right)^2=u$ có $t=12\sqrt u$. Với $u=0{,}49$ thì được $12\cdot0{,}7=8{,}4$ phút.
3. Được. Nhân với $36$ rồi lấy phần nguyên: có $36$ kết quả từ $0$ đến $35$ với xác suất như nhau, đúng bằng số cặp mặt của hai con xúc xắc. Ở đây $36\cdot0{,}7712=27{,}76$ cho $27$. Chia cho $6$: $27=4\cdot6+3$. Cộng thêm $1$ vào mỗi số, hai con xúc xắc ra $5$ và $4$.
4. Mỗi sợi dài $\frac13$. Sợi thứ nhất chứa $\frac16$ cho chốn thứ ba và $\frac16$ cho chốn thứ nhất. Chốn thứ nhất còn cần $\frac13$, vừa đầy sợi thứ hai. Chốn thứ hai lấp đầy sợi thứ ba. Mỗi lần chọn, ta lấy một sợi, sợi nào cũng với xác suất $\frac13$, rồi lấy một điểm trên sợi ấy.
5. Gieo xúc xắc, gặp mặt $6$ thì gieo lại. Ta được một trong năm số với xác suất như nhau. Lần gieo tiếp theo, chẵn hay lẻ, quyết định giữa nhóm $0$ đến $4$ và nhóm $5$ đến $9$. Bước đầu trung bình tốn $\frac65$ lần gieo, bước sau tốn $1$ lần, cộng lại là $2{,}2$.
6. Chừng $34$ tách. Khoảng cách lớn hơn $2$ có xác suất $e^{-2^2/2}=e^{-2}=0{,}135$. Hướng thì độc lập với khoảng cách và không ưu tiên phía nào, nên một phần tư số tách ấy nằm ở phía bên phải và phía sau. $1000\cdot\frac{0{,}135}4$ là chừng $34$.
7. Cậu ghi $1,2,1,2,\dots$ và được mỗi phòng một nửa. Tỉ lệ đúng là $\frac14$ và $\frac34$. Vị khách ít khi rời căn phòng nặng, và những buổi tối ở lại ấy chính là phần Oliver bỏ sót. Buổi tối không có gì xảy ra cũng phải được đếm.
8. Máy qua cả hai mươi phép thử với xác suất $0{,}95^{20}=0{,}36$. Vậy có ít nhất một phép thử bắt nhầm với xác suất $0{,}64$. Ai thử nhiều thì phải chờ đợi vài lần báo động nhầm.
9. Không. Lúc cậu dừng, mặt ngửa nhiều hơn mặt sấp, nên tỉ lệ nào cũng lớn hơn $\frac12$, và trung bình cũng vậy. Với xác suất $\frac12$ cậu dừng ngay sau một lần tung, tỉ lệ là $1$. Với xác suất $\frac18$ cậu dừng sau ba lần tung, tỉ lệ là $\frac23$. (Xác suất để sớm muộn cậu cũng dừng là $1$: đó là chuyến đi dọc con phố ở Chương 12.) Trung bình đúng bằng $\frac\pi4=0{,}785$, được tính ở nơi khác. Đồng xu thì công bằng. Quy tắc dừng thì không.

*Hai mươi hàng rào.* Với $100$ lượt, chỉ có hàng rào số $8$ trượt khỏi đường thẳng. Khi số lượt tăng lên thì thế này:

![Hình 4. Mỗi cột hai mươi hàng rào, từ 100, 400 và 1600 lượt, cột nào cũng với số khởi đầu 700. Hàng rào trượt có màu cam.](figs/04-vi.svg)

| Số lượt cho mỗi hàng rào | 100 | 400 | 1600 |
|---|---:|---:|---:|
| Xê dịch chừng, tính trung bình | 0,085 | 0,043 | 0,022 |
| Số hàng rào trượt trong 20 hàng rào này | 1 | 4 | 1 |
| Về lâu dài, số hàng rào trượt trong 100 | 4,4 | 5,5 | 4,8 |

Số lượt gấp bốn thì hàng rào hẹp đi một nửa. Nhưng hàng rào không vì thế mà đúng hơn, vì ta đã dựng sao cho chừng $95$ trong $100$ hàng rào là đúng. Thêm công sức thì mua được hàng rào hẹp hơn, còn lời hứa vẫn như cũ. Bốn trên hai mươi là gặp vận rủi: từ bốn hàng rào trượt trở lên chỉ gặp ở chừng $2$ trong $100$ buổi sáng.
:::

## Sổ tay của cả chương

Đậu đã trở về túi. Alice viết cả tám buổi tối lên một trang giấy, còn Oliver ăn chiếc bánh kếp, vì chẳng ai cần đo nữa.

| Truyện | Câu hỏi | Cách làm | Hình ảnh để nhớ | Lời dặn |
|---|---|---|---|---|
| May rủi từ quy tắc | Số công bằng lấy từ đâu? | Nhân lên rồi giữ phần dư | Bánh xe nhiều răng | Ghi lại số khởi đầu |
| Đọc ngược | Làm sao có một khoảng đợi? | Lên độ cao $u$ rồi nhìn xuống | Các vị khách trên cầu thang | Trung bình đúng chưa chắc phân phối đã đúng |
| Năm chốn | Làm sao chọn theo trọng số? | Những cây gậy dài bằng nhau, nhiều nhất hai màu | Cây gậy chống bị cưa | Các độ dài phải vừa khít |
| Bỏ phần không khít | Nếu không ai đọc ngược được đường cong? | Đặt một cái hộp bao quanh, giữ phần nằm dưới đường cong | Đậu trong ngăn kéo | Cái giá phải trả là những hạt đậu bị bỏ |
| Hai ngọn đồi | Làm sao có số theo phân phối chuẩn? | Một khoảng cách và một hướng | Tách trà trên đĩa lót | Tổng mười hai số không ra tới những chỗ thật xa |
| Sai bao nhiêu? | Một ước lượng đáng tin đến đâu? | Trung bình, kèm mức xê dịch | Hàng rào ở $\frac{11}{15}$ | Sai số giảm một nửa thì công việc gấp bốn |
| Chỉ cần tỉ lệ | Nếu không biết tổng các trọng số? | Hỏi phòng bên cạnh, đôi khi ở lại | Thẻ chìa khóa có miếng chì | Các buổi tối không độc lập với nhau |
| Ngăn nắp quá | Có đúng là may rủi không? | Bình phương độ lệch, hoặc khoảng cách lớn nhất | Tờ giấy viết trong bồn tắm | Qua được phép thử chưa phải là chứng minh |

::: {.verse}
**Cái máy trong sảnh**

| Bánh xe răng khít, quay đều,
| Không may không rủi mà nhiều trò hay:
| Tách trà, hạt đậu tới tay,
| Cọp bằng giấy cũng đêm ngày dạo chơi.
| Hỏi xem đúng được mấy mươi,
| Máy không biết nói, chỉ cười răng cưa.
| Số đầu ghi sẵn hay chưa?
| Sai bao nhiêu đấy, khi vừa đếm xong?
| Có người thử máy hay không?
| Trả lời cho đủ, mọi lòng mới tin.
:::

## Cánh cửa tiếp theo

Đúng lúc ấy ông Bodmur từ khu vườn bước vào, tay cầm một cái bát. Suốt ba đêm, bát sữa đầy đã được để ngoài ấy. Bây giờ bát không còn giọt nào.

"Cọp đã đến," ông nói, và đã với tay lấy cuốn sổ ghi tên khách.

Alice hỏi ông chắc đến đâu. Ông Bodmur nhớ đến hàng rào và đáp: mười một phần mười lăm, cho ba đêm. Đó là xác suất để bát sữa cạn, nếu chỉ có cọp uống sữa ấy. Oliver ra ngoài, quỳ xuống chỗ đặt bát. Những dấu chân trên đất ướt chỉ to bằng đồng xu và dẫn đến cửa sổ bếp. Mèo Euclid đang ngồi ở đó liếm ria.

![Hình 5. Mười ba chiếc chìa khóa của cả tập trên tấm bảng sau quầy.](figs/05-vi.svg)

Sau quầy treo những chiếc chìa khóa, và trên mười ba tấm thẻ đầu tiên ông Bodmur đã ghi những nơi Alice và Oliver từng qua: trạm hải quan và phòng xử án, bến phà của người lái đò, gác diều đầy gió, tòa tháp treo cồng, và nơi này. Mỗi nơi một thứ khác nhau, nhưng ở đâu cũng có hai câu hỏi giúp được họ. Bạn chắc đến đâu? Và làm sao bạn biết? Câu thứ nhất cần một con số. Câu thứ hai cần cái mô hình đứng sau con số ấy: những gì có thể xảy ra, cái gì độc lập với cái gì, và còn ai nữa thích uống sữa.

Tàu chạy lúc 4 giờ 10, có lẽ. Lần này không còn chương nào ở phía sau, và câu hỏi cuối cùng theo bạn vào va li. Sớm muộn gì cũng có người nói với bạn một con số và tỏ ra rất chắc chắn. Khi ấy bạn sẽ hỏi gì?
