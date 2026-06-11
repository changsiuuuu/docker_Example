resource "random_password" "tunnel_secret" {
  length  = 64
  special = false
}

resource "cloudflare_tunnel" "vmware_tunnel" {
  account_id = var.cloudflare_account_id
  name       = "vmware-local-tunnel"
  secret     = base64encode(random_password.tunnel_secret.result)
}

# https://leechs.shop으로 접속했을때
# https://dev.leechs.shop으로 접속했을때도 분기하고싶으면 vmware_dns2로 이름을 바꾸고
# name = "dev" 도 바꾼다. vmware_dns 란 이름도 바꿀 수 있다. 얼마든지 필요한만큼 서브도메인 추가가능함
resource "cloudflare_record" "vmware_dns" {
  zone_id = var.cloudflare_zone_id
  name    = "@"
  content = "${cloudflare_tunnel.vmware_tunnel.id}.cfargotunnel.com"
  type    = "CNAME"
  proxied = true
}


resource "cloudflare_tunnel_config" "vmware_config" {
  account_id = cloudflare_tunnel.vmware_tunnel.account_id
  tunnel_id  = cloudflare_tunnel.vmware_tunnel.id

# 위에서 추가했으면 ingress rule 을 하나 더 만든다 .. hostname = "dev.${var.domain_name}"
# service  = "http://<dev 노드의 ip>:80" 
  config {
    ingress_rule {
      hostname = var.domain_name
      # ALB의 DNS나 Master EC2의 localhost 등으로 트래픽 전달
      service  = "http://localhost:80" 
    }
    ingress_rule {
      service = "http_status:404"
    }
  }
}