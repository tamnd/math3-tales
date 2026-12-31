---
title: Từ đường cong ngược về con tàu
form: 2
quote: Sáu giờ sáng nay tôi thấy một con tàu không có ở đó cập bến. Tàu vào muộn.
by: Bà dắt hai con ngỗng
---

Sáu giờ sáng, người lái đò đứng trên bến vắng mà mắng một con tàu. "TÀU ĐẾN MUỘN!" ông gọi to. Sau chòi, Oliver đội một ngọn đèn trên đầu, đứng chờ được cho vào bến.

Chuyến đò trưa thì họ tập dượt đã lâu, với chiếc hộp trà và tám tờ vé. Giờ đến lượt tàu dầu đèn, và ở đây chiếc hộp không giúp được. Bốn chuyến thì một chuyến đúng giờ, còn lại tàu vào ở một thời điểm nào đó trong ba giờ. Mỗi thời điểm sẽ cần một tờ vé riêng. Thay cho chiếc hộp, trên vách chòi có một cái bánh lái cũ. Người lái đò đã viết số lên vành, từ 0 đi trọn một vòng đến 1, và có một cây kim chỉ vào vành. Ai đẩy bánh lái thì nhận được một số giữa 0 và 1, và ta giả sử không chỗ nào trên vành hơn chỗ nào.

Vậy là họ đã có một số công bằng. Nhưng một số công bằng thì chưa phải là một con tàu.

## Bảy phần mười

Alice đẩy bánh lái. Kim dừng ở 0,7.

Oliver tính ngay: 0,7 của ba giờ là 2,1 giờ, vậy tàu vào lúc 6 giờ 16. Họ làm như thế một hồi, cho đến khi cậu bé cọ ván cầu ra hỏi vì sao con tàu này không bao giờ đúng giờ. Trong sổ của cảng, cứ bốn buổi chiều có một buổi tàu vào đúng 4 giờ 10. Với cách của Oliver, mọi thời điểm trong ba giờ đều như nhau, và đúng 4 giờ 10 thì xác suất là 0.

Còn thiếu điều gì? Bánh lái không biết con tàu dầu đèn. Mọi điều đã biết về độ trễ của tàu nằm trong đường cong $F$ ở truyện 3.3: tại 4 giờ 10 đường cong nhảy lên $\tfrac14$, rồi đi lên từ từ và đạt 1 lúc 7 giờ 10. Từ trước tới giờ, ta mang đến đó một giờ và mang về một độ cao. Lần này Alice mang đến một độ cao.

Cô đặt ngón tay lên mép trái của hình, ở độ cao 0,7, rồi đi sang phải cho đến khi gặp đường cong. Từ đó cô đi thẳng xuống. Ngón tay dừng ở 1,8 giờ sau 4 giờ 10, tức là 5 giờ 58.

![Hình 1. Mang số của bánh lái sang phải đến đường cong, rồi đi xuống tới giờ vào bến.](figs/01-vi.svg)

Cũng có thể tính. Sau 4 giờ 10, khi đã qua $t$ giờ, đường cong cao $\tfrac{1+t}4$. Muốn độ cao ấy bằng $u$ thì $t=4u-1$, và với $u=0{,}7$ ta được 1,8.

Còn nếu kim chỉ 0,1? Ở độ cao này ngón tay không gặp điểm nào của đường cong. Ngón tay đi xuyên qua bước nhảy. Ngay trước 4 giờ 10, đường cong còn ở 0, và đúng 4 giờ 10 đã ở $\tfrac14$, cao hơn 0,1 rồi. Vì thế Alice không hỏi lúc nào đường cong cao *đúng bằng* số ấy. Cô hỏi **lúc nào đường cong lần đầu tiên cao ít nhất bằng số ấy**. Đó là 4 giờ 10. Cả một phần tư đầu của vành, từ 0 đến 0,25, đều cho 4 giờ 10, không sai một phút. Đây chính là phần tư mà Oliver đã để thiếu.

| Số trên bánh lái | 0,1 | 0,25 | 0,4 | 0,5 | 0,7 | 0,95 |
|---|---:|---:|---:|---:|---:|---:|
| Tàu vào bến lúc | 4.10 | 4.10 | 4.46 | 5.10 | 5.58 | 6.58 |

![Hình 2. Đường cong đặt nằm nghiêng: phía dưới là số trên bánh lái, bên trái là giờ. Bước nhảy đã thành một đoạn nằm ngang.](figs/02-vi.svg)

::: {.verse}
**Con tàu từ bánh lái**

| Đẩy nhẹ một vòng bánh lái quay,
| Dừng đâu cũng được, cứ nơi này.
| Lên cao bằng số, rồi sang phải,
| Gặp vạch cong thì dừng bước ngay.
|
| Thả thẳng từ đây xuống trục giờ,
| Con tàu vừa ló giữa sương mờ.
| Kim mà chỉ thấp, dây vừa hạ,
| Tàu đã nằm ngay ở bến chờ.
:::

## Hai trăm con tàu trước bữa sáng

Khi tập dượt, một giờ chỉ kéo dài một phút, và với các chuyến sau thì không ai phải đội đèn đi lại nữa. Họ đẩy bánh lái 200 lần và ghi giờ vào bến theo lối của văn phòng cảng.

| Giờ vào bến | đúng 4.10 | đến 4.40 | đến 5.10 | đến 5.40 | đến 6.10 | đến 6.40 | đến 7.10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sổ của cảng | 50 | 25 | 25 | 25 | 25 | 25 | 25 |
| Từ bánh lái | 55 | 20 | 18 | 35 | 29 | 21 | 22 |

Mỗi chuyến chỉ được đếm một lần, ở cột đầu tiên phù hợp. Hai dòng không giống nhau, và cũng không cần giống, vì 200 buổi chiều thật khác cũng sẽ cho những số khác. Để so sánh, Alice vẽ đường cong của các chuyến tập dượt chồng lên đường cũ. Với mỗi giờ, đường ấy cho biết bao nhiêu phần của 200 chuyến đã vào bến. Ở chỗ hai đường xa nhau nhất, khoảng hở là 0,045. Với 2 000 chuyến, khoảng hở ấy là 0,018, và với 20 000 chuyến là 0,004. (Với những dãy dài này, một máy tính đã làm thay bánh lái.)

![Hình 3. Đường cong thật và cầu thang của 200 chuyến tập dượt. Không chỗ nào hai đường cách nhau quá 0,045.](figs/03-vi.svg)

Khoảng hở ấy tiến tới 0 với xác suất 1: đó là một định lí. Công cụ để chứng minh sẽ có ở chương 10 và 11, còn đến lúc ấy ta tạm tin. Nhưng không bảng nào chứng minh được rằng *cách làm* là đúng. Một lỗi nhỏ có thể nấp sau khoảng hở 0,004. Muốn chắc, ta cần một lí do.

## Hai câu hỏi luôn cùng câu trả lời

Lí do chỉ dài một dòng. Cứ để kim ở 0,7, tức là tàu vào lúc 5 giờ 58, rồi với một giờ khác bất kì, ta hỏi hai câu. Đến giờ ấy tàu đã vào bến chưa? Và 0,7 có không quá độ cao của đường cong tại giờ ấy không?

| Giờ | Độ cao của đường cong | 0,7 không quá độ cao này? | Tàu đã vào bến? |
|---|---:|---|---|
| 5.10 | 0,5 | không | chưa |
| 5.58 | 0,7 | có | rồi |
| 6.10 | 0,75 | có | rồi |

Hai câu trả lời luôn đi đôi với nhau, với mỗi số $u$ của bánh lái và mỗi đường cong loại này. Hãy xét mọi thời điểm mà đường cong cao ít nhất bằng $u$. Đường cong không bao giờ đi xuống. Vậy một khi đã đạt độ cao ấy thì đường cong giữ được mãi, và các thời điểm này kéo dài liền một mạch kể từ một thời điểm đầu tiên. Bản thân thời điểm đầu tiên có thuộc về chúng không? Nếu đường cong nhảy đúng ở đó thì đây là câu hỏi về chấm đặc trong truyện 3.3. Chấm đặc nằm ở trên: tại bước nhảy, đường cong đã có giá trị phía trên. Vậy thời điểm đầu tiên thuộc về chúng. Thời điểm đầu tiên ấy chính là giờ vào bến của con tàu ta làm ra. Vì thế "đến $x$ tàu đã vào" và "$u$ không quá $F(x)$" nói cùng một điều.

![Hình 4. Đến x tàu đã vào bến khi và chỉ khi kim dừng trong cung đậm từ 0 đến F(x).](figs/04-vi.svg)

Phần còn lại chỉ là đo. Xác suất để kim dừng giữa 0 và $F(x)$ là bao nhiêu? Không chỗ nào hơn chỗ nào, nên xác suất bằng độ dài của cung ấy, và độ dài ấy là $F(x)$. **Con tàu tập dượt đã vào bến đến lúc $x$ với xác suất $F(x)$, đúng như con tàu thật.** Điều này đúng với mỗi giờ $x$. Vậy hai con tàu có cùng đường cong, và theo truyện 3.3, có cùng phân phối.

Oliver nhớ lại con tàu đầu tiên của mình. Con tàu ấy cũng có một số công bằng, nhưng nhầm đường cong.

Không chỗ nào ta dùng đến việc $F$ là của tàu dầu đèn. Ta chỉ dùng ba điều: đường cong không bao giờ đi xuống, đi từ 0 đến 1, và tại bước nhảy thì có giá trị phía trên. Ở truyện 3.3, mỗi số ngẫu nhiên có một đường cong với ba tính chất ấy. Bây giờ chiều ngược lại cũng đã mở: với mỗi đường cong có ba tính chất ấy, có một số ngẫu nhiên. Một cái bánh lái là đủ cho tất cả.

## Hàng khách trên bánh lái

Có đủ cho cả chuyến đò trưa không? Đường của chuyến này là cầu thang ở truyện 3.4, với các độ cao $\tfrac18$, $\tfrac48$, $\tfrac78$ và 1. Ngón tay đi sang phải cho đến khi gặp cầu thang, ở bậc đầu tiên đủ cao.

| Số trên bánh lái | không quá 1/8 | hơn 1/8, không quá 4/8 | hơn 4/8, không quá 7/8 | hơn 7/8 |
|---|---:|---:|---:|---:|
| Số khách | 0 | 1 | 2 | 3 |
| Xác suất | 1/8 | 3/8 | 3/8 | 1/8 |

![Hình 5. Cầu thang của chuyến đò trưa cắt vành bánh lái thành bốn cung. Đó là tám tờ vé trong hộp trà.](figs/05-vi.svg)

Người lái đò nhìn bánh lái, rồi nhìn chiếc hộp của mình. Một vé ghi 0, ba vé ghi 1, ba vé ghi 2, một vé ghi 3. Chiếc hộp xưa nay vẫn là một cái bánh lái, chỉ có điều là vuông.

Ở độ cao $\tfrac12$ có một chuyện riêng. Tại đó cầu thang nằm ngang, từ 1 đến 2, và ngón tay trượt dọc cả một bậc. Chữ "lần đầu tiên" quyết định: 1. Cao hơn một chút là thành 2. Vậy một đoạn nằm ngang của đường cong trở thành một bước nhảy trên đường về.

## Khi nào thì bắc ấm nước?

Ông đầu bếp khách sạn không cần tập dượt, nhưng ông muốn có nước sôi cho thủy thủ. Ông muốn nước sôi đúng vào lúc mà tàu đã vào bến với xác suất một nửa. Đó là chính giữa ba giờ, ông nghĩ, vậy là 5 giờ 40.

Nhưng đến 5 giờ 40 thì tàu đã vào với xác suất $\tfrac58$, vì phần tư đúng giờ kéo điểm giữa về phía trước. Ông phải vào đường cong ở độ cao $\tfrac12$, và ở đó là 5 giờ 10. Giá trị này gọi là **trung vị**: ít nhất một nửa xác suất nằm từ đó trở về trước, và ít nhất một nửa nằm từ đó trở về sau. Còn nồi súp phải giữ nóng đến lúc nào, để tàu đã vào với xác suất 0,9? Đọc đường cong ở độ cao 0,9, ta được 6 giờ 46. Mỗi giá trị như thế là một **phân vị**.

![Hình 6. Cùng đường cong ấy, đọc ngược ở ba độ cao.](figs/06-vi.svg)

Trung vị không nhất thiết chỉ có một. Buổi trưa, ít nhất một nửa xác suất nằm ở "không quá 1", và ít nhất một nửa nằm ở "từ 1 trở lên". Nhưng với 2 cũng vậy, và với mọi số nằm giữa cũng vậy. Nếu phải nêu một số duy nhất thì chữ "lần đầu tiên" cho số nhỏ nhất, là 1.

## Có về lại được bánh lái không?

Giờ Alice đi theo chiều kia. Cô lấy một con tàu đã vào bến và đọc độ cao của đường cong tại giờ tàu vào. Có ra lại một số công bằng không?

Với tàu thư thì có. Đường cong của tàu thư đi từ 0 đến 1 không có bước nhảy nào, nên đi qua mọi độ cao $u$ giữa 0 và 1. Độ cao tại giờ vào bến không quá $u$ khi và chỉ khi tàu đã vào đến thời điểm cuối cùng mà đường cong cao bằng $u$. Xác suất của điều ấy là giá trị của đường cong ở đó, tức là chính $u$. Lập luận này đúng cho mọi đường cong không có bước nhảy.

Với tàu dầu đèn thì hỏng. Tại mọi giờ vào bến, đường cong của tàu này cao ít nhất $\tfrac14$, nên một độ cao như 0,1 không bao giờ xuất hiện. Một phần tư số chuyến cho đúng $\tfrac14$. Cả một cung của vành, sau bước nhảy, chỉ còn là một điểm, và nhìn con tàu thì không ai nói được kim đã dừng ở đâu trên cung ấy.

![Hình 7. Độ cao của 60 chuyến tàu thư nằm rải khắp nơi. Độ cao của 60 chuyến tàu dầu đèn dồn đống ở 1/4, và dưới đó không có gì.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ bánh lái đến con tàu.](figs/08-vi.svg)

Đến chủ nhật thì nửa thị trấn đã ra đẩy bánh lái. Riêng cậu bé cọ ván cầu không đủ kiên nhẫn. Cậu nghĩ trong đầu ra ba mươi hai con tàu, viết lên giấy, kẹp tờ giấy vào giữa những tờ khác, và chẳng ai nói gì. Rồi Alice đặt hai tờ cạnh nhau. Trông hai tờ muộn ngang nhau. Chỉ nhìn các con số, có thể biết con tàu nào là do nghĩ ra không?

## Bí mật toán học

> Cho $F$ là một đường cong không bao giờ đi xuống, liên tục phải và đi từ 0 đến 1. Với $0<u<1$, **hàm phân vị** là
>
> $$F^{-1}(u)=\inf\{x:F(x)\ge u\}.$$
>
> 1. Với mỗi $x$: $F^{-1}(u)\le x$ khi và chỉ khi $u\le F(x)$.
> 2. Nếu $U$ có phân phối đều trên $(0;1)$ thì $X=F^{-1}(U)$ có hàm phân phối $F$.
> 3. **Trung vị** của $X$ là một số $m$ có $\mathbb P(X\le m)\ge\frac12$ và $\mathbb P(X\ge m)\ge\frac12$. Số nhỏ nhất như thế là $F^{-1}(\frac12)$.
> 4. Nếu $X$ có hàm phân phối $F$ và $F$ liên tục thì $F(X)$ có phân phối đều trên $(0;1)$.

Cách đọc các kí hiệu: trong dấu ngoặc nhọn là mọi $x$ mà tại đó đường cong cao ít nhất bằng $u$, và $\inf$ là đầu mút trái của tập hợp ấy. Ở đây đầu mút thuộc về tập hợp, nên đó là $x$ đầu tiên. Số $-1$ nhỏ đọc là "ngược", không có nghĩa là $1/F$. Ta bỏ hai độ cao 0 và 1 ra ngoài, vì có những đường cong đến gần mà không bao giờ chạm tới. "Phân phối đều trên $(0;1)$" nghĩa là: với mỗi $x$ giữa 0 và 1, xác suất để số ấy không quá $x$ là $x$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Hàm phân vị | Ngón tay sang phải, rồi đi xuống | Biến một xác suất thành một giá trị |
| Ở bước nhảy | Một phần tư đầu của vành bánh lái | Làm ra một giá trị hay gặp |
| Ở đoạn nằm ngang | Bậc thang từ 1 đến 2 | Thấy chỗ mà đường về nhảy |
| Hai câu hỏi cùng câu trả lời | Cung đậm trên vành | Chứng minh rằng cách làm đúng |
| Trung vị | Ấm nước của ông đầu bếp | Nêu một điểm giữa, có thể bị một bước nhảy kéo đi |
| Từ con tàu về bánh lái | 60 tàu dầu đèn, không tàu nào dưới 1/4 | Kiểm tra một đường cong không có bước nhảy |

## Thử nghĩ xem

1. Hãy vẽ đường cong của một con xúc xắc công bằng với các số từ 1 đến 6. Nếu kim chỉ 0,4 thì ngón tay tìm được số nào? Xúc xắc có những trung vị nào?
2. Một mũi phi tiêu cắm vào tấm bia tròn bán kính 1, những phần diện tích bằng nhau có xác suất bằng nhau. Khoảng cách tới tâm không quá $r$ với xác suất $r^2$. Làm thế nào để có khoảng cách ấy từ bánh lái, và trung vị là bao nhiêu?
3. Có người đọc "lần đầu tiên cao hơn $u$" thay cho "cao ít nhất bằng $u$". Với chuyến đò trưa và $u=\tfrac12$ thì có gì khác? Phân phối của hàng khách tập dượt có đổi không?

::: {.answers}
**Lời giải.** 1. Cầu thang có các độ cao $\tfrac16$, $\tfrac26$, $\tfrac36$ và cứ thế. Độ cao đầu tiên ít nhất bằng 0,4 là $\tfrac36$, nên ngón tay tìm được 3. Không quá 3 có xác suất $\tfrac12$, và ít nhất 4 cũng vậy, nên mọi số từ 3 đến 4 đều là trung vị. 2. Từ $r^2=u$ ta có $r=\sqrt u$: đẩy bánh lái rồi lấy căn bậc hai. Trung vị là $\sqrt{\tfrac12}\approx0{,}71$, vì những vòng phía ngoài có nhiều diện tích hơn. 3. Tại $u=\tfrac12$, câu trả lời giờ là 2 chứ không phải 1, và dòng có hai câu hỏi không còn đúng ở đó. Phân phối thì vẫn vậy, vì xác suất để kim dừng đúng ở $\tfrac12$ là 0.
:::

## Ghi chú lịch sử

**Trong vòng tội lỗi.** Năm 1951, John von Neumann viết về số ngẫu nhiên cho những máy tính đầu tiên. Một trong các câu hỏi của ông chính là câu hỏi của truyện này: từ những số rải đều, làm sao có được một phân phối bất kì? Câu trả lời của ông là hàm ngược của hàm phân phối. Con người có thể tra bảng mà đọc ra khá nhanh, ông nói, nhưng với máy thì cách ấy dễ thành cồng kềnh, và ông đi tìm những mẹo ít bước hơn. Ông cũng cảnh báo rằng ai muốn làm ra chữ số ngẫu nhiên bằng phép tính thì đang sống trong tội lỗi, vì một phép tính lúc nào cũng cho cùng một kết quả. Những con số cho các dãy tàu dài của chúng ta đến từ chính một phép tính như thế, và người ta gọi chúng là số giả ngẫu nhiên.

*Nguồn: J. von Neumann, "Various techniques used in connection with random digits", G. E. Forsythe ghi lại, National Bureau of Standards, Applied Mathematics Series 3, 1951, đọc ngày 31 tháng 12 năm 2026.*
